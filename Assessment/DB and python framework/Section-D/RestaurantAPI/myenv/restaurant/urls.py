from django.urls import path
from . import views

urlpatterns = [
    path(
        'api/menu/<int:restaurant_id>/',
        views.restaurant_menu_api,
        name='restaurant_menu_api'
    ),
]