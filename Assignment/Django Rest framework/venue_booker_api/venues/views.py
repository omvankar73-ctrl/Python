from django.contrib.auth.models import User
from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404
import requests
from twilio.base.exceptions import TwilioException
from twilio.rest import Client
from rest_framework import filters
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet

from .models import Venue
from .pagination import VenueFeedPagination, VenueLimitOffsetPagination
from .permissions import IsOwnerOrReadOnly
from .serializers import (
    CitySerializer,
    EnquirySerializer,
    OrganiserSerializer,
    VenueSerializer,
    VenueV2Serializer,
)

class CityListView(APIView):
    permission_classes = [AllowAny]
    versioning_class = None

    def get(self, request):

        cities = [
            {'name': 'Ahmedabad', 'state': 'Gujarat', 'venue_count': 12},
            {'name': 'Mumbai', 'state': 'Maharashtra', 'venue_count': 25},
            {'name': 'Jaipur', 'state': 'Rajasthan', 'venue_count': 8},
            {'name': 'Bengaluru', 'state': 'Karnataka', 'venue_count': 30},
            {'name': 'Pune', 'state': 'Maharashtra', 'venue_count': 15},
            {'name': 'Surat', 'state': 'Gujarat', 'venue_count': 6},
        ]

        serializer = CitySerializer(cities, many=True)

        return Response(serializer.data)
class OrganiserListView(APIView):
    versioning_class = None

    def get(self, request):
        organisers = User.objects.all()
        serializer = OrganiserSerializer(organisers, many=True)
        return Response(serializer.data)


class VenueViewSet(ModelViewSet):
    queryset = Venue.objects.all().order_by("id")
    serializer_class = VenueSerializer
    pagination_class = VenueLimitOffsetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "city"]
    ordering_fields = ["price_per_day", "capacity", "name"]

    def get_serializer_class(self):
        if getattr(self.request, "version", None) == "v2":
            return VenueV2Serializer
        return VenueSerializer

    def get_permissions(self):
        if self.action == "destroy":
            return [IsAdminUser()]
        return [IsAuthenticated(), IsOwnerOrReadOnly()]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class VenueFeedViewSet(ReadOnlyModelViewSet):
    queryset = Venue.objects.all().order_by("-created_at", "-id")
    serializer_class = VenueSerializer
    pagination_class = VenueFeedPagination
    versioning_class = None


@api_view(["GET"])
def venue_weather(request, venue_id):
    venue = get_object_or_404(Venue, pk=venue_id)
    api_key = getattr(settings, "OPENWEATHER_API_KEY", "")
    if not api_key or api_key == "YOUR_API_KEY":
        return Response(
            {"detail": "OpenWeatherMap API key is not configured."},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    try:
        weather_response = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": venue.city, "appid": api_key, "units": "metric"},
            timeout=5,
        )
    except requests.exceptions.RequestException:
        return Response(
            {"detail": "Weather service unavailable"},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    if weather_response.status_code == 404:
        return Response(
            {"detail": "City not found"}, status=status.HTTP_404_NOT_FOUND
        )
    if weather_response.status_code != 200:
        return Response(
            {"detail": "Weather service unavailable"},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    try:
        weather_data = weather_response.json()
        temperature = weather_data["main"]["temp"]
        condition = weather_data["weather"][0]["main"]
    except (KeyError, IndexError, TypeError, ValueError):
        return Response(
            {"detail": "Weather service unavailable"},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    bad_weather = {"Rain", "Drizzle", "Thunderstorm"}
    outdoor_ok = not (venue.is_outdoor and condition in bad_weather)
    return Response(
        {
            "venue": venue.name,
            "city": venue.city,
            "temp_c": temperature,
            "condition": condition,
            "outdoor_ok": outdoor_ok,
        }
    )


@api_view(["GET"])
def github_user(request, username):
    try:
        github_response = requests.get(
            f"https://api.github.com/users/{username}",
            headers={"Accept": "application/vnd.github+json", "User-Agent": "venue-booker-api"},
            timeout=5,
        )
    except requests.exceptions.RequestException:
        return Response(
            {"detail": "GitHub service unavailable"},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    if github_response.status_code == 404:
        return Response(
            {"detail": "GitHub user not found"}, status=status.HTTP_404_NOT_FOUND
        )
    if github_response.status_code != 200:
        return Response(
            {"detail": "GitHub service unavailable"},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    try:
        user_data = github_response.json()
        result = {
            "login": user_data["login"],
            "public_repos": user_data["public_repos"],
            "followers": user_data["followers"],
        }
    except (KeyError, TypeError, ValueError):
        return Response(
            {"detail": "GitHub service unavailable"},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )
    return Response(result)


@api_view(["GET"])
def venue_price_hint(request, venue_id):
    venue = get_object_or_404(Venue, pk=venue_id)
    try:
        response = requests.post(
            "http://127.0.0.1:8001/price-hint",
            json={"capacity": venue.capacity, "is_outdoor": venue.is_outdoor},
            timeout=5,
        )
        if response.status_code != 200:
            return Response(
                {"detail": "Pricing service unavailable"},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        suggested_price = response.json()["suggested_price"]
    except (requests.exceptions.RequestException, KeyError, TypeError, ValueError):
        return Response(
            {"detail": "Pricing service unavailable"},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    current_price = venue.price_per_day
    return Response(
        {
            "venue": venue.name,
            "current_price": current_price,
            "suggested_price": suggested_price,
            "difference": suggested_price - current_price,
        }
    )


@api_view(["POST"])
def create_enquiry(request, version=None):
    serializer = EnquirySerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    twilio_settings = (
        settings.TWILIO_ACCOUNT_SID,
        settings.TWILIO_AUTH_TOKEN,
        settings.TWILIO_PHONE_NUMBER,
        settings.VERIFIED_RECIPIENT_NUMBER,
    )
    if not all(twilio_settings):
        return Response(
            {"detail": "SMS service is not configured."},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    enquiry = serializer.validated_data
    venue = Venue.objects.get(pk=enquiry["venue_id"])
    message = (
        f"New enquiry from {enquiry['name']} for {venue.name} "
        f"on {enquiry['event_date'].isoformat()}."
    )
    try:
        sms_client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
        sms_client.messages.create(
            body=message,
            from_=settings.TWILIO_PHONE_NUMBER,
            to=settings.VERIFIED_RECIPIENT_NUMBER,
        )
    except TwilioException:
        return Response(
            {"detail": "SMS service is unavailable."},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    send_mail(
        subject=f"Enquiry received for {venue.name}",
        message=(
            f"Hello {enquiry['name']},\n\n"
            f"We received your enquiry for {venue.name} on "
            f"{enquiry['event_date'].isoformat()}."
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[enquiry["email"]],
    )
    return Response(
        {"success": True, "message": "Enquiry received"},
        status=status.HTTP_201_CREATED,
    )


# These legacy endpoints keep their original unversioned URL paths.
for unversioned_view in (venue_weather, github_user, venue_price_hint):
    unversioned_view.cls.versioning_class = None
