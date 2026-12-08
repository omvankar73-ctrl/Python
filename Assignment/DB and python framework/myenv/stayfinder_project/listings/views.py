from django.shortcuts import render

from django.http import HttpResponse


pgs = [
    {'name': 'Sunrise PG', 'area': 'Gota', 'monthly_rent': 5000},
    {'name': 'Royal PG', 'area': 'Satellite', 'monthly_rent': 8000},
    {'name': 'Comfort Stay', 'area': 'Navrangpura', 'monthly_rent': 6000},
    {'name': 'Green Villa PG', 'area': 'Bopal', 'monthly_rent': 10000},
    {'name': 'Student Home PG', 'area': 'Vastrapur', 'monthly_rent': 4000},
    {'name': 'Premium Living PG', 'area': 'Thaltej', 'monthly_rent': 12000}
]


def pg_list(request):
    html = "<h1>Available PG Listings</h1><ul>"

    for pg in pgs:
        html += f"""
        <li>
            {pg['name']} -
            {pg['area']} -
            ₹{pg['monthly_rent']}
        </li>
        """

    html += "</ul>"

    return HttpResponse(html)


def pg_detail(request, pg_id):

    if pg_id < 1 or pg_id > len(pgs):
        return HttpResponse('PG not found', status=404)

    pg = pgs[pg_id - 1]

    html = f"""
    <h1>PG Details</h1>
    <p>Name: {pg['name']}</p>
    <p>Area: {pg['area']}</p>
    <p>Monthly Rent: ₹{pg['monthly_rent']}</p>
    """

    return HttpResponse(html)
