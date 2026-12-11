import json
import math
import os

from django.conf import settings
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages
from django.core.mail import EmailMultiAlternatives
from django.db import connection, reset_queries, transaction
from django.db.models import Avg, Count, F, Max, Min, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.html import strip_tags
from django.views.decorators.http import require_POST

from .forms import LocalityForm, PGForm, VisitRequestForm
from .models import Booking, Locality, PG
from .utils import haversine


def pg_list(request):
    return render(request, 'listings/pg_list.html', {'pgs': PG.objects.all()})


def pg_search(request):
    query = request.GET.get('q', '')
    gender = request.GET.get('gender', '')
    max_rent = request.GET.get('max_rent', '')

    pgs = PG.objects.select_related('locality').exclude(available_beds=0)
    if query:
        pgs = pgs.filter(Q(name__icontains=query) | Q(locality__name__icontains=query))
    if gender:
        pgs = pgs.filter(gender_type=gender)
    if max_rent:
        try:
            pgs = pgs.filter(monthly_rent__lte=int(max_rent))
        except ValueError:
            pgs = pgs.none()

    return render(request, 'listings/pg_search.html', {
        'pgs': pgs,
        'q': query,
        'gender': gender,
        'max_rent': max_rent,
        'gender_choices': PG.GENDER_CHOICES,
    })


def pg_stats(request):
    rent_stats = PG.objects.aggregate(
        total_pgs=Count('monthly_rent'),
        average_rent=Avg('monthly_rent'),
        minimum_rent=Min('monthly_rent'),
        maximum_rent=Max('monthly_rent'),
    )
    localities = Locality.objects.annotate(pg_count=Count('pg')).order_by('-pg_count')
    return render(request, 'listings/pg_stats.html', {
        'rent_stats': rent_stats,
        'localities': localities,
    })


def locality_overview(request):
    localities = Locality.objects.prefetch_related('pg_set')
    if settings.DEBUG:
        reset_queries()
    localities = list(localities)
    print(len(connection.queries))
    return render(request, 'listings/locality_overview.html', {'localities': localities})


def pg_detail(request, pk):
    pg = get_object_or_404(PG, pk=pk)
    return render(request, 'listings/pg_detail.html', {'pg': pg})


@login_required
@require_POST
def book_pg(request, pk):
    pg = get_object_or_404(PG, pk=pk)
    if pg.available_beds <= 0:
        messages.error(request, 'This PG has no available beds to reserve.')
        return redirect('pg_detail', pk=pg.pk)

    booking = Booking.objects.create(tenant=request.user, pg=pg, token_amount=1000)
    return redirect('booking_detail', pk=booking.pk)


@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(
        Booking.objects.select_related('pg', 'tenant'),
        pk=pk,
        tenant=request.user,
    )
    payment_result = request.GET.get('payment', '')
    payment_messages = {
        'success': 'Payment successful. Your booking is paid.',
        'cancelled': 'Payment cancelled. Your booking is still pending and you can retry.',
        'pending': 'Payment is pending. Your booking has not been confirmed yet.',
        'failed': 'Payment failed or the PG has no remaining available beds.',
    }
    return render(request, 'listings/booking_detail.html', {
        'booking': booking,
        'payment_message': payment_messages.get(payment_result, ''),
    })


@login_required
@require_POST
def create_checkout(request, pk):
    booking = get_object_or_404(Booking, pk=pk, tenant=request.user)
    if booking.status != Booking.STATUS_PENDING:
        messages.error(request, 'Only pending bookings can be paid.')
        return redirect('booking_detail', pk=booking.pk)

    secret_key = os.environ.get('STRIPE_SECRET_KEY', '')
    if not secret_key.startswith('sk_test_'):
        messages.error(request, 'Set STRIPE_SECRET_KEY to a Stripe TEST secret key before checkout.')
        return redirect('booking_detail', pk=booking.pk)

    import stripe
    stripe.api_key = secret_key

    if booking.stripe_session_id:
        try:
            existing_session = stripe.checkout.Session.retrieve(booking.stripe_session_id)
        except stripe.StripeError:
            messages.error(request, 'Could not check the existing Stripe checkout. Please try again.')
            return redirect('booking_detail', pk=booking.pk)
        if existing_session.status == 'open' and existing_session.url:
            return redirect(existing_session.url)

    success_url = request.build_absolute_uri(reverse('payment_success'))
    success_url += '?session_id={CHECKOUT_SESSION_ID}'
    cancel_url = request.build_absolute_uri(reverse('payment_cancel', args=[booking.pk]))

    try:
        session = stripe.checkout.Session.create(
            mode='payment',
            currency='inr',
            line_items=[{
                'price_data': {
                    'currency': 'inr',
                    'product_data': {'name': 'PG Booking Token'},
                    'unit_amount': 100000,
                },
                'quantity': 1,
            }],
            success_url=success_url,
            cancel_url=cancel_url,
            client_reference_id=str(booking.pk),
            metadata={'booking_id': str(booking.pk)},
        )
    except stripe.StripeError:
        messages.error(request, 'Stripe could not create a checkout session. Please try again.')
        return redirect('booking_detail', pk=booking.pk)

    booking.stripe_session_id = session.id
    booking.save(update_fields=['stripe_session_id'])
    return redirect(session.url)


@login_required
def payment_success(request):
    session_id = request.GET.get('session_id', '')
    booking = get_object_or_404(
        Booking,
        stripe_session_id=session_id,
        tenant=request.user,
    )
    secret_key = os.environ.get('STRIPE_SECRET_KEY', '')
    if not secret_key.startswith('sk_test_'):
        messages.error(request, 'Set STRIPE_SECRET_KEY to a Stripe TEST secret key to verify payment.')
        return redirect('booking_detail', pk=booking.pk)

    import stripe
    stripe.api_key = secret_key
    try:
        session = stripe.checkout.Session.retrieve(session_id)
    except stripe.StripeError:
        messages.error(request, 'Stripe could not verify this payment. The booking remains unchanged.')
        return redirect('booking_detail', pk=booking.pk)

    if session.id != booking.stripe_session_id:
        messages.error(request, 'The Stripe session does not match this booking.')
        return redirect('booking_detail', pk=booking.pk)

    result = 'pending'
    with transaction.atomic():
        booking = Booking.objects.select_for_update().get(pk=booking.pk)
        if booking.status == Booking.STATUS_PAID:
            result = 'success'
        elif booking.status != Booking.STATUS_PENDING:
            result = 'failed'
        elif session.payment_status == 'paid':
            pg = PG.objects.select_for_update().get(pk=booking.pg_id)
            if pg.available_beds > 0:
                beds_updated = PG.objects.filter(pk=pg.pk, available_beds__gt=0).update(
                    available_beds=F('available_beds') - 1
                )
                if beds_updated:
                    booking.status = Booking.STATUS_PAID
                    booking.save(update_fields=['status'])
                    result = 'success'
                else:
                    booking.status = Booking.STATUS_FAILED
                    booking.save(update_fields=['status'])
                    result = 'failed'
            else:
                booking.status = Booking.STATUS_FAILED
                booking.save(update_fields=['status'])
                result = 'failed'
        elif session.status == 'expired':
            booking.status = Booking.STATUS_FAILED
            booking.save(update_fields=['status'])
            result = 'failed'

    return redirect(f"{reverse('booking_detail', args=[booking.pk])}?payment={result}")


@login_required
def payment_cancel(request, pk):
    booking = get_object_or_404(Booking, pk=pk, tenant=request.user)
    return redirect(f"{reverse('booking_detail', args=[booking.pk])}?payment=cancelled")


def nearby_pgs(request):
    latitude = request.GET.get('lat', '23.0275')
    longitude = request.GET.get('lng', '72.5594')
    radius_km = request.GET.get('radius_km', '5')
    error = ''
    nearby = []

    try:
        search_lat = float(latitude)
        search_lng = float(longitude)
        radius = float(radius_km)
        if not all(math.isfinite(value) for value in (search_lat, search_lng, radius)):
            raise ValueError
        if not -90 <= search_lat <= 90 or not -180 <= search_lng <= 180:
            raise ValueError
        if radius < 0:
            raise ValueError
    except (TypeError, ValueError):
        error = 'Enter valid latitude, longitude, and a non-negative radius.'
    else:
        pgs = PG.objects.select_related('locality').filter(
            latitude__isnull=False,
            longitude__isnull=False,
        )
        for pg in pgs:
            distance = haversine(search_lat, search_lng, pg.latitude, pg.longitude)
            if distance <= radius:
                pg.distance_km = distance
                nearby.append(pg)
        nearby.sort(key=lambda pg: pg.distance_km)

    return render(request, 'listings/nearby_pgs.html', {
        'pgs': nearby,
        'lat': latitude,
        'lng': longitude,
        'radius_km': radius_km,
        'error': error,
    })


@login_required
@permission_required('listings.change_pg', raise_exception=True)
def edit_pg(request, pk):
    pg = get_object_or_404(PG, pk=pk)
    if request.method == 'POST':
        form = PGForm(request.POST, request.FILES, instance=pg)
        if form.is_valid():
            form.save()
            return redirect('pg_detail', pk=pg.pk)
    else:
        form = PGForm(instance=pg)
    return render(request, 'listings/edit_pg.html', {'form': form, 'pg': pg})


@login_required
@permission_required('listings.delete_pg', raise_exception=True)
def delete_pg(request, pk):
    pg = get_object_or_404(PG, pk=pk)
    if request.method == 'POST':
        pg.delete()
        return redirect('pg_list')
    return render(request, 'listings/delete_pg_confirm.html', {'pg': pg})


@require_POST
def update_beds(request, pk):
    pg = get_object_or_404(PG, pk=pk)
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'error': 'Request body must contain valid JSON.'}, status=400)

    beds = data.get('available_beds') if isinstance(data, dict) else None
    if isinstance(beds, bool) or not isinstance(beds, int) or not 0 <= beds <= 20:
        return JsonResponse({'error': 'Available beds must be an integer from 0 to 20.'}, status=400)

    pg.available_beds = beds
    pg.save(update_fields=['available_beds'])
    return JsonResponse({'pk': pg.pk, 'name': pg.name, 'available_beds': beds})


def visit_request(request):
    if request.method == 'POST':
        form = VisitRequestForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            file_path = os.path.join(settings.BASE_DIR, 'visit_requests.txt')
            with open(file_path, 'a') as file:
                file.write(
                    f"{data['visitor_name']}, {data['phone']}, "
                    f"{data['visit_date']}, {data['people_count']}\n"
                )

            context = {
                'visitor_name': data['visitor_name'],
                'visit_date': data['visit_date'],
                'people_count': data['people_count'],
                'pgs': PG.objects.all()[:3],
            }
            html = render_to_string('listings/emails/visit_email.html', context)
            email = EmailMultiAlternatives(
                'Your visit request is received', strip_tags(html), None, [data['email']]
            )
            email.attach_alternative(html, 'text/html')
            email.send()
            return render(request, 'listings/visit_request.html', {
                'form': VisitRequestForm(),
                'thank_you': f"Thank you, {data['visitor_name']}! Your visit request has been submitted."
            })
    else:
        form = VisitRequestForm()
    return render(request, 'listings/visit_request.html', {'form': form})


@login_required
@permission_required('listings.add_pg', raise_exception=True)
def add_pg(request):
    if request.method == 'POST':
        form = PGForm(request.POST, request.FILES)
        if form.is_valid():
            pg = form.save(commit=False)
            pg.owner = request.user
            pg.save()
            return redirect('pg_list')
    else:
        form = PGForm()
    return render(request, 'listings/add_pg.html', {'form': form})


def add_locality(request):
    if request.method == 'POST':
        form = LocalityForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_pg')
    else:
        form = LocalityForm()
    return render(request, 'listings/add_locality.html', {'form': form})
