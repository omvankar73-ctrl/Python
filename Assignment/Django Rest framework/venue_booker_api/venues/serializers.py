from decimal import Decimal

from django.core.validators import RegexValidator
from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Venue


class CitySerializer(serializers.Serializer):
    name = serializers.CharField()
    state = serializers.CharField()
    venue_count = serializers.IntegerField()


class OrganiserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]


class VenueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venue
        fields = "__all__"
        read_only_fields = ["owner"]

    def validate_capacity(self, value):
        if value < 10:
            raise serializers.ValidationError("Capacity must be at least 10.")
        return value

    def validate_price_per_day(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price per day must be greater than 0.")
        return value


class VenueV2Serializer(VenueSerializer):
    price_per_guest = serializers.SerializerMethodField()

    class Meta(VenueSerializer.Meta):
        fields = "__all__"

    def get_price_per_guest(self, venue):
        price = venue.price_per_day / Decimal(venue.capacity)
        return format(price, ".2f")


class EnquirySerializer(serializers.Serializer):
    venue_id = serializers.IntegerField()
    name = serializers.CharField(max_length=100, allow_blank=False, trim_whitespace=True)
    email = serializers.EmailField()
    phone = serializers.CharField(
        max_length=16,
        validators=[
            RegexValidator(
                regex=r"^\+[1-9]\d{7,14}$",
                message="Enter a phone number in international format, such as +14155552671.",
            )
        ],
    )
    event_date = serializers.DateField()

    def validate_venue_id(self, value):
        if not Venue.objects.filter(pk=value).exists():
            raise serializers.ValidationError("Venue does not exist.")
        return value
