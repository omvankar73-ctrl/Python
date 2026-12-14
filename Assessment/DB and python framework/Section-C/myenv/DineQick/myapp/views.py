from decimal import Decimal, InvalidOperation
from pathlib import Path

from django.conf import settings
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import CustomerProfileForm
from .models import CustomerProfile, MenuItem, Order, OrderItem, Restaurant


def _user_cart(request):
    # A session cart belongs to the first authenticated user who uses it.
    if request.session.get('cart_user_id') != request.user.id:
        request.session['cart'] = {}
        request.session['cart_user_id'] = request.user.id
    return request.session.get('cart', {})


def _cart_rows(request):
    cart_data = _user_cart(request) if request.user.is_authenticated else {}
    rows = []
    subtotal = Decimal('0.00')
    for item_id, quantity in cart_data.items():
        try:
            item = MenuItem.objects.get(pk=int(item_id), is_available=True, restaurant__is_active=True)
            quantity = int(quantity)
            if quantity < 1 or quantity > 20:
                continue
        except (MenuItem.DoesNotExist, ValueError, TypeError):
            continue
        line_total = item.price * quantity
        rows.append({'id': item.id, 'menu_item': item, 'quantity': quantity, 'line_total': line_total})
        subtotal += line_total
    if rows and len({row['menu_item'].restaurant_id for row in rows}) > 1:
        restaurant_id = rows[0]['menu_item'].restaurant_id
        rows = [row for row in rows if row['menu_item'].restaurant_id == restaurant_id]
        request.session['cart'] = {str(row['menu_item'].id): row['quantity'] for row in rows}
        subtotal = sum((row['line_total'] for row in rows), Decimal('0.00'))
    delivery_fee = Decimal('40.00') if rows else Decimal('0.00')
    tax = (subtotal * Decimal('0.05')).quantize(Decimal('0.01'))
    return rows, subtotal, delivery_fee, tax, subtotal + delivery_fee + tax


def home(request):
    return render(request, 'index.html', {
        'featured_restaurants': Restaurant.objects.filter(is_active=True),
        'featured_items': MenuItem.objects.filter(is_available=True, restaurant__is_active=True)[:6],
    })


def about(request):
    return render(request, 'about.html')


def restaurants(request):
    return render(request, 'restaurants.html', {
        'restaurants': Restaurant.objects.filter(is_active=True),
        'cuisines': Restaurant.objects.filter(is_active=True).order_by('cuisine').values_list('cuisine', flat=True).distinct(),
    })


def restaurant_detail(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, pk=restaurant_id, is_active=True)
    return render(request, 'restaurant_detail.html', {
        'restaurant': restaurant,
        'menu_items': restaurant.menu_items.filter(is_available=True),
    })


def menu(request):
    restaurant = None
    restaurant_id = request.GET.get('restaurant')
    if restaurant_id:
        restaurant = get_object_or_404(Restaurant, pk=restaurant_id, is_active=True)
        menu_items = restaurant.menu_items.filter(is_available=True)
    else:
        menu_items = MenuItem.objects.filter(is_available=True, restaurant__is_active=True)
    return render(request, 'menu.html', {
        'restaurant': restaurant,
        'menu_items': menu_items,
        'categories': menu_items.order_by('category').values_list('category', flat=True).distinct(),
    })


def food_detail(request):
    item_id = request.GET.get('food') or request.POST.get('item_id')
    food_item = get_object_or_404(MenuItem, pk=item_id, is_available=True, restaurant__is_active=True) if item_id else None
    return render(request, 'product.html', {'food_item': food_item})


@login_required(login_url='myapp:login')
def addcart(request):
    if request.method != 'POST':
        return redirect('myapp:menu')
    item = get_object_or_404(MenuItem, pk=request.POST.get('item_id'), is_available=True, restaurant__is_active=True)
    try:
        quantity = int(request.POST.get('quantity', '1'))
        if quantity < 1 or quantity > 20:
            raise ValueError
    except (ValueError, TypeError):
        return render(request, 'product.html', {'food_item': item, 'error': 'Choose a quantity from 1 to 20.'})

    cart_data = _user_cart(request)
    restaurant_ids = set()
    for item_id in cart_data:
        try:
            cart_item = MenuItem.objects.get(pk=int(item_id), is_available=True, restaurant__is_active=True)
            restaurant_ids.add(cart_item.restaurant_id)
        except (MenuItem.DoesNotExist, ValueError, TypeError):
            continue
    if restaurant_ids and item.restaurant_id not in restaurant_ids:
        return render(request, 'product.html', {
            'food_item': item,
            'error': 'Your cart can contain dishes from one restaurant at a time.',
        })
    new_quantity = int(cart_data.get(str(item.id), 0)) + quantity
    if new_quantity > 20:
        return render(request, 'product.html', {
            'food_item': item,
            'error': 'The maximum quantity for a dish is 20.',
        })
    cart_data[str(item.id)] = new_quantity
    request.session['cart'] = cart_data
    return redirect('myapp:cart')


@login_required(login_url='myapp:login')
def cart(request):
    rows, subtotal, delivery_fee, tax, total = _cart_rows(request)
    return render(request, 'cart.html', {
        'cart_items': rows, 'subtotal': subtotal, 'delivery_fee': delivery_fee, 'tax': tax, 'total': total,
    })


@login_required(login_url='myapp:login')
def updatecart(request):
    if request.method == 'POST':
        cart_data = _user_cart(request)
        for item_id in list(cart_data):
            try:
                quantity = int(request.POST.get(f'quantity_{item_id}', cart_data[item_id]))
                if quantity < 1 or quantity > 20:
                    raise ValueError
                cart_data[item_id] = quantity
            except (ValueError, TypeError):
                messages.error(request, 'Choose a quantity from 1 to 20.')
                return redirect('myapp:cart')
        request.session['cart'] = cart_data
    return redirect('myapp:cart')


@login_required(login_url='myapp:login')
def deletecart(request):
    if request.method == 'POST':
        cart_data = _user_cart(request)
        item_id = request.POST.get('item_id', '')
        cart_data.pop(item_id, None)
        request.session['cart'] = cart_data
    return redirect('myapp:cart')


@login_required(login_url='myapp:login')
def checkout(request):
    rows, subtotal, delivery_fee, tax, total = _cart_rows(request)
    if not rows:
        return redirect('myapp:cart')
    profile, _ = CustomerProfile.objects.get_or_create(user=request.user)
    return render(request, 'checkout.html', {
        'cart_items': rows, 'subtotal': subtotal, 'delivery_fee': delivery_fee, 'tax': tax, 'total': total,
        'profile': profile,
    })


@login_required(login_url='myapp:login')
def placeorder(request):
    if request.method != 'POST':
        return redirect('myapp:checkout')
    rows, subtotal, delivery_fee, tax, total = _cart_rows(request)
    if not rows:
        return redirect('myapp:cart')
    required_fields = ('full_name', 'phone', 'address', 'city', 'state', 'pincode')
    delivery = {key: request.POST.get(key, '').strip() for key in required_fields}
    if not all(delivery.values()):
        return render(request, 'checkout.html', {'cart_items': rows, 'subtotal': subtotal, 'delivery_fee': delivery_fee,
            'tax': tax, 'total': total, 'error': 'Complete all delivery details before placing your order.'})
    if request.POST.get('payment_method') != 'cash':
        return render(request, 'checkout.html', {'cart_items': rows, 'subtotal': subtotal, 'delivery_fee': delivery_fee,
            'tax': tax, 'total': total, 'error': 'Select cash on delivery to continue.'})
    try:
        with transaction.atomic():
            # Reload current prices and availability immediately before saving.
            fresh_rows = []
            for row in rows:
                item = MenuItem.objects.get(pk=row['menu_item'].pk, is_available=True, restaurant__is_active=True)
                fresh_rows.append((item, row['quantity']))
            subtotal = sum((item.price * quantity for item, quantity in fresh_rows), Decimal('0.00'))
            total = subtotal + delivery_fee + (subtotal * Decimal('0.05')).quantize(Decimal('0.01'))
            order = Order.objects.create(
                customer=request.user, restaurant=fresh_rows[0][0].restaurant, total_amount=total,
                delivery_name=delivery['full_name'], phone=delivery['phone'], address=delivery['address'],
                city=delivery['city'], state=delivery['state'], pincode=delivery['pincode'],
            )
            for item, quantity in fresh_rows:
                OrderItem.objects.create(order=order, menu_item=item, quantity=quantity, price=item.price)
    except (MenuItem.DoesNotExist, InvalidOperation, ValueError):
        return render(request, 'checkout.html', {'cart_items': rows, 'subtotal': subtotal, 'delivery_fee': delivery_fee,
            'tax': tax, 'total': total, 'error': 'A dish became unavailable. Please review your cart.'})

    request.session['cart'] = {}
    try:
        send_mail('FreshBite order confirmation', f'Your order #{order.pk} has been received. Total: ₹{order.total_amount}.',
                  settings.DEFAULT_FROM_EMAIL, [request.user.email], fail_silently=False)
    except Exception:
        pass
    log_file = Path(settings.BASE_DIR) / 'orders_log.txt'
    log_handle = None
    try:
        log_handle = log_file.open('a', encoding='utf-8')
        log_handle.write(f'Order #{order.pk} | {request.user.username} | {order.total_amount}\n')
    except Exception:
        pass
    finally:
        if log_handle:
            log_handle.close()
    return redirect('myapp:thankyou', order_id=order.pk)


@login_required(login_url='myapp:login')
def thankyou(request, order_id):
    order = get_object_or_404(Order, pk=order_id, customer=request.user)
    return render(request, 'order_confirmation.html', {'order': order})


@login_required(login_url='myapp:login')
def myorders(request):
    return render(request, 'order_history.html', {'orders': Order.objects.filter(customer=request.user).order_by('-created_at')})


@login_required(login_url='myapp:login')
def orderdetail(request, order_id):
    order = get_object_or_404(Order, pk=order_id, customer=request.user)
    return render(request, 'order_confirmation.html', {'order': order})


@login_required(login_url='myapp:login')
def uprofile(request):
    customer, _ = CustomerProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = CustomerProfileForm(request.POST, request.FILES, instance=customer)
        if form.is_valid():
            profile = form.save()
            name = request.POST.get('name', '').strip()
            if name:
                parts = name.split(maxsplit=1)
                request.user.first_name = parts[0]
                request.user.last_name = parts[1] if len(parts) > 1 else ''
                request.user.save()
            return redirect('myapp:profile')
    else:
        form = CustomerProfileForm(instance=customer)
    return render(request, 'account.html', {
        'customer': customer, 'orders': Order.objects.filter(customer=request.user).order_by('-created_at'), 'form': form,
    })


def register(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phone = request.POST.get('phone', '').strip()
        password = request.POST.get('password', '')
        if not name or not email or not phone:
            return render(request, 'register.html', {'error': 'Complete all fields.'})
        if password != request.POST.get('confirm_password', ''):
            return render(request, 'register.html', {'error': 'Passwords do not match.'})
        try:
            validate_password(password)
        except ValidationError as error:
            return render(request, 'register.html', {'error': ' '.join(error.messages)})
        if User.objects.filter(email__iexact=email).exists():
            return render(request, 'register.html', {'error': 'An account already uses that email.'})
        username = email
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'That email cannot be used as a username.'})
        user = User.objects.create_user(username=username, email=email, password=password)
        parts = name.split(maxsplit=1)
        user.first_name = parts[0]
        user.last_name = parts[1] if len(parts) > 1 else ''
        user.save()
        CustomerProfile.objects.create(user=user, phone=phone)
        return redirect('myapp:login')
    return render(request, 'register.html')


def user_login(request):
    next_url = request.GET.get('next', '')
    if request.method == 'GET' and (next_url.startswith('/cart/add/') or next_url.startswith('/food/')):
        messages.info(request, 'Please login first to add items to your cart.')
    if request.method == 'POST':
        identity = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=identity, password=password)
        if user is None:
            try:
                user_record = User.objects.get(email__iexact=identity)
                user = authenticate(request, username=user_record.username, password=password)
            except User.DoesNotExist:
                user = None
        if user:
            auth_login(request, user)
            next_url = request.POST.get('next') or request.GET.get('next')
            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                return redirect(next_url)
            return redirect('myapp:home')
        return render(request, 'login.html', {'error': 'Email/username or password is incorrect.'})
    return render(request, 'login.html')


def user_logout(request):
    if request.method == 'POST':
        auth_logout(request)
    return redirect('myapp:home')


def contact(request):
    return render(request, 'contact.html')
