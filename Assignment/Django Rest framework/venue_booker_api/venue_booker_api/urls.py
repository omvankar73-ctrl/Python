"""
URL configuration for venue_booker_api project.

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
from django.urls import include, path, re_path
from rest_framework.routers import DefaultRouter, SimpleRouter
from rest_framework.authtoken.views import obtain_auth_token

from venues.views import (
    CityListView,
    OrganiserListView,
    VenueFeedViewSet,
    VenueViewSet,
    create_enquiry,
    github_user,
    venue_price_hint,
    venue_weather,
)

obtain_auth_token.cls.versioning_class = None

router = DefaultRouter()
router.register("venues", VenueViewSet, basename="venue")

feed_router = SimpleRouter()
feed_router.register("feed", VenueFeedViewSet, basename="venue-feed")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    path('api/token/', obtain_auth_token, name='api-token'),
    path('api/cities/', CityListView.as_view(), name='city-list'),
    path('api/organisers/', OrganiserListView.as_view(), name='organiser-list'),
    path('api/venue-weather/<int:venue_id>/', venue_weather, name='venue-weather'),
    path('api/github/<str:username>/', github_user, name='github-user'),
    path('api/price-hint/<int:venue_id>/', venue_price_hint, name='venue-price-hint'),
    path('api/<str:version>/enquiries/', create_enquiry, name='enquiry-create'),
    re_path(r'^api/(?P<version>v[0-9]+)/', include(router.urls)),
    path('api/', include(feed_router.urls)),
]
