from django.urls import path
from . import views

app_name = 'myapp'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('restaurants/', views.restaurants, name='restaurants'),
    path('restaurants/<int:restaurant_id>/', views.restaurant_detail, name='restaurant_detail'),
    path('menu/', views.menu, name='menu'),
    path('food/', views.food_detail, name='food_detail'),
    path('cart/add/', views.addcart, name='addcart'),
    path('cart/', views.cart, name='cart'),
    path('cart/update/', views.updatecart, name='updatecart'),
    path('cart/delete/', views.deletecart, name='deletecart'),
    path('checkout/', views.checkout, name='checkout'),
    path('login/', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('account/', views.uprofile, name='profile'),
    path('orders/', views.myorders, name='myorders'),
    path('orders/<int:order_id>/', views.orderdetail, name='orderdetail'),
    path('orders/<int:order_id>/thank-you/', views.thankyou, name='thankyou'),
    path('placeorder/', views.placeorder, name='placeorder'),
    path('contact/', views.contact, name='contact'),
    path('logout/', views.user_logout, name='logout'),
]
