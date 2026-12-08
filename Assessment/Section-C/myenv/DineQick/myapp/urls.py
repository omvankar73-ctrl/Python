from django.urls import path
from . import views

app_name = 'myapp'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('restaurants/', views.restaurants, name='restaurants'),
    path('menu/', views.menu, name='menu'),
    path('food/', views.food_detail, name='food_detail'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('login/', views.login_page, name='login'),
    path('register/', views.register, name='register'),
    path('account/', views.profile, name='profile'),
    path('contact/', views.contact, name='contact'),
    path('logout/', views.logout, name='logout'),
]
