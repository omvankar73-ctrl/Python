from django.contrib import admin
from .models import CustomerProfile, MenuItem, Order, OrderItem, Restaurant


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'cuisine', 'phone', 'address', 'is_active', 'created_at')
    search_fields = ('name', 'cuisine', 'address')
    list_filter = ('is_active', 'cuisine', 'created_at')


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'category', 'price', 'is_available')
    search_fields = ('name', 'description', 'category')
    list_filter = ('restaurant', 'category', 'is_available')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'restaurant', 'total_amount', 'status', 'created_at')
    search_fields = ('customer__username', 'restaurant__name')
    list_filter = ('status', 'created_at')


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'menu_item', 'quantity', 'price')
    search_fields = ('menu_item__name', 'order__id')
    list_filter = ('menu_item',)


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone')
    search_fields = ('user__username', 'user__email', 'phone')
    list_filter = ('user__is_active',)
