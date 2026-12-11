"""
URL configuration for stayfinder_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from listings import views

urlpatterns = [
    path('', views.pg_list, name='home'),
    path('pgs/', views.pg_list, name='pg_list'),
    path('search/', views.pg_search, name='pg_search'),
    path('nearby/', views.nearby_pgs, name='nearby_pgs'),
    path('pgs/<int:pk>/book/', views.book_pg, name='book_pg'),
    path('bookings/<int:pk>/', views.booking_detail, name='booking_detail'),
    path('bookings/<int:pk>/checkout/', views.create_checkout, name='create_checkout'),
    path('payments/success/', views.payment_success, name='payment_success'),
    path('bookings/<int:pk>/cancel/', views.payment_cancel, name='payment_cancel'),
    path('stats/', views.pg_stats, name='pg_stats'),
    path('localities/', views.locality_overview, name='locality_overview'),
    path('pgs/<int:pk>/', views.pg_detail, name='pg_detail'),
    path('pgs/<int:pk>/edit/', views.edit_pg, name='edit_pg'),
    path('pgs/<int:pk>/delete/', views.delete_pg, name='delete_pg'),
    path('pgs/<int:pk>/beds/', views.update_beds, name='update_beds'),
    path('visit/', views.visit_request, name='visit_request'),
    path('pgs/add/', views.add_pg, name='add_pg'),
    path('localities/add/', views.add_locality, name='add_locality'),

]
