from pyexpat.errors import messages
from django.shortcuts import render, redirect
from django.contrib.auth.models import User

def register(request):
    if request.method=='POST':
        try:
           User.objects.get(email=request.POST['email'])
           msg = 'Email already exists'
           return render(request, 'register.html', {'msg': msg})
        except:
            if request.POST['password'] == request.POST['confirm_password']:
                user = User.objects.create_user(
                    username=request.POST['username'],
                    email=request.POST['email'],
                    password=request.POST['password']
                )
                user.save()
                msg = 'User created successfully'
                return redirect('login')
            else:
                msg = 'Passwords do not match'
                return render(request, 'register.html', {'msg': msg})
    


def user_login(request):
    return render(request, 'login.html')

def home(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def restaurants(request):
    return render(request, 'restaurants.html')


def menu(request):
    return render(request, 'menu.html')


def food_detail(request):
    return render(request, 'product.html')


def cart(request):
    return render(request, 'cart.html')


def checkout(request):
    return render(request, 'checkout.html')


def login_page(request):
    return render(request, 'login.html')


def register(request):
    return render(request, 'register.html')


def profile(request):
    # The existing account page contains the profile and order history UI.
    return render(request, 'account.html')


def contact(request):
    return render(request, 'contact.html')


def logout(request):
    # The existing frontend simulates authentication in local storage.
    return redirect('home')
