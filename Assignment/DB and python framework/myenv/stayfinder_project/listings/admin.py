from django.contrib import admin
from .models import Booking, Locality, PG


@admin.register(Locality)
class LocalityAdmin(admin.ModelAdmin):
    list_display = ('name', 'city')


@admin.register(PG)
class PGAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'locality',
        'monthly_rent',
        'gender_type',
        'available_beds',
        'photo',
        'owner',
        'latitude',
        'longitude',
        'rent_band'
    )

    fields = (
        'name',
        'locality',
        'monthly_rent',
        'gender_type',
        'available_beds',
        'photo',
        'owner',
        'latitude',
        'longitude',
    )

    ordering = ('monthly_rent',)

    search_fields = ('name', 'locality__name', 'owner__username')

    list_filter = ('gender_type', 'locality', 'owner')

    @admin.display(description='Rent band')
    def rent_band(self, obj):
        if obj.monthly_rent < 6000:
            return 'Budget'
        elif obj.monthly_rent < 10000:
            return 'Standard'
        else:
            return 'Premium'


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('tenant', 'pg', 'token_amount', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('tenant__username', 'pg__name')
    readonly_fields = ('created_at',)
