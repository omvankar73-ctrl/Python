from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.shortcuts import get_object_or_404
from functools import wraps

from .models import Restaurant, MenuItem


def api_login_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.user.is_authenticated:
            return JsonResponse(
                {'message': 'Authentication required'},
                status=403
            )

        return view_func(request, *args, **kwargs)

    return wrapper


@require_GET
@api_login_required
def restaurant_menu_api(request, restaurant_id):

    try:
        restaurant = Restaurant.objects.get(id=restaurant_id)

    except Restaurant.DoesNotExist:
        return JsonResponse(
            {'error': 'Restaurant not found'},
            status=404
        )

    menu_items = MenuItem.objects.filter(
        restaurant=restaurant,
        available=True
    )

    max_price = request.GET.get('max_price')

    if max_price:
        menu_items = menu_items.filter(price__lte=max_price)

    data = []

    for item in menu_items:
        data.append({
            'name': item.name,
            'price': str(item.price),
            'category': item.category
        })

    return JsonResponse(data, safe=False)