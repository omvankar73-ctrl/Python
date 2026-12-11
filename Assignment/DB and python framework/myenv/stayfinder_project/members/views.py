import random
import re
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import Group, User
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib.auth.forms import SetPasswordForm
from .forms import ForgotPasswordForm, OTPForm, ProfileForm, SignupForm
from .models import Profile
from listings.models import Booking, PG
from .sms import send_sms


def profile_edit(request):
    if not request.user.is_authenticated:
        return redirect('login')

    profile, _created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated.')
            return redirect('profile_edit')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'members/profile_edit.html', {'form': form, 'profile': profile})

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save()
            role = form.cleaned_data['role']
            group, created = Group.objects.get_or_create(name=role)
            user.groups.add(group)
            login(request, user)
            return redirect('/')

    else:
        form = SignupForm()

    return render(request, 'members/signup.html', {'form': form})


@login_required
def dashboard(request):
    if request.user.groups.filter(name='Owner').exists():
        pgs = PG.objects.filter(owner=request.user).select_related('locality')
        total_beds = pgs.aggregate(total_beds=Sum('available_beds'))['total_beds'] or 0
        return render(request, 'members/owner_dashboard.html', {
            'pgs': pgs,
            'total_beds': total_beds,
        })

    pgs = PG.objects.filter(available_beds__gt=0).select_related('locality').order_by('monthly_rent')[:5]
    return render(request, 'members/tenant_dashboard.html', {'pgs': pgs})


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(tenant=request.user).select_related(
        'pg__locality'
    ).order_by('-created_at')
    return render(request, 'members/my_bookings.html', {'bookings': bookings})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('/')

    else:
        form = AuthenticationForm(request)

    return render(request, 'members/login.html', {'form': form})

def forgot_password(request):

    if request.method == 'POST':
        form = ForgotPasswordForm(request.POST)

        if form.is_valid():

            email = form.cleaned_data['email']

            try:
                user = User.objects.get(email=email)

                otp = random.randint(100000, 999999)

                request.session['otp'] = otp
                request.session['otp_email'] = email
                request.session['tries'] = 0
                request.session['otp_verified'] = False

                request.session.set_expiry(
                    settings.OTP_VALIDITY_SECONDS
                )

                send_mail(
                    'StayFinder Password Reset OTP',
                    f'Your OTP is {otp}. '
                    f'Verify it at /members/verify-otp/',
                    settings.DEFAULT_FROM_EMAIL,
                    [email]
                )

                profile = Profile.objects.filter(user=user).first()
                phone = profile.phone.strip() if profile and profile.phone else ''
                if phone:
                    if re.fullmatch(r'\d{10}', phone):
                        phone = '+91' + phone
                    send_sms(phone, f'Your StayFinder password reset OTP is {otp}.')
                else:
                    messages.info(
                        request,
                        'No profile phone number is saved. The reset OTP was sent by email only.'
                    )

            except User.DoesNotExist:
                pass

            return redirect('verify_otp')

    else:
        form = ForgotPasswordForm()

    return render(request, 'members/forget_password.html', {
        'form': form
    })
def verify_otp(request):

    if request.method == 'POST':

        form = OTPForm(request.POST)

        if form.is_valid():

            entered_otp = form.cleaned_data['otp']
            session_otp = request.session.get('otp')

            if session_otp is None:
                return redirect('forgot_password')

            if str(entered_otp) == str(session_otp):

                request.session['otp_verified'] = True

                return redirect('reset_password')

            else:

                tries = request.session.get('tries', 0)
                tries += 1

                request.session['tries'] = tries

                if tries >= 3:

                    request.session.pop('otp', None)
                    request.session.pop('otp_email', None)
                    request.session.pop('tries', None)

                    return redirect('forgot_password')

                return render(request, 'members/verify_otp.html', {
                    'form': form,
                    'error': f'Wrong OTP! Attempts remaining: {3 - tries}'
                })

    else:
        form = OTPForm()

    if request.session.get('otp') is None:
        return redirect('forgot_password')

    return render(request, 'members/verify_otp.html', {
        'form': form
    })
def reset_password(request):

    if not request.session.get('otp_verified'):
        return redirect('forgot_password')

    email = request.session.get('otp_email')

    try:
        user = User.objects.get(email=email)

    except User.DoesNotExist:
        request.session.flush()
        return redirect('forgot_password')

    if request.method == 'POST':

        form = SetPasswordForm(user, request.POST)

        if form.is_valid():

            form.save()

            request.session.flush()

            return redirect('login')

    else:
        form = SetPasswordForm(user)

    return render(request, 'members/reset_password.html', {
        'form': form
    })
def logout_view(request):
    logout(request)
    return redirect('/')
