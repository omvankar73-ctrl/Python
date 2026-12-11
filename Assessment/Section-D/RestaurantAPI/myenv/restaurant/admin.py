from django.contrib import admin

from restaurant.models import MenuItem, Restaurant

# Register your models here.
admin.site.register(Restaurant)
admin.site.register(MenuItem)