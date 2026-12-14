from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from myapp.models import MenuItem, Restaurant


RESTAURANTS = [
    {
        'name': 'The Spice Garden', 'cuisine': 'Indian',
        'description': 'A welcoming neighbourhood kitchen serving rich North Indian curries, fragrant rice and fresh breads.',
        'address': '18 Green Park Road, Pune', 'phone': '020-5550-0101',
        'image': 'restaurants/the-spice-garden.jpg',
        'items': [
            ('Paneer Butter Masala', 'Indian mains', 'Soft paneer simmered in a velvety tomato, butter and cashew gravy.', '285.00', 'menu_items/spice-paneer-butter-masala.jpg'),
            ('Veg Biryani', 'Rice', 'Aromatic basmati rice layered with seasonal vegetables, herbs and gentle spices.', '240.00', 'menu_items/spice-veg-biryani.jpg'),
            ('Butter Naan', 'Breads', 'Tandoor baked leavened bread brushed with warm butter.', '55.00', 'menu_items/spice-butter-naan.jpg'),
            ('Dal Tadka', 'Indian mains', 'Slow cooked yellow lentils finished with cumin, garlic and a sizzling tadka.', '195.00', 'menu_items/spice-dal-tadka.jpg'),
            ('Chole Bhature', 'Indian mains', 'Punjabi chickpea curry served with two fluffy fried bhature.', '225.00', 'menu_items/spice-chole-bhature.jpg'),
            ('Masala Dosa', 'South Indian', 'Crisp rice crepe filled with spiced potato, served with sambar and chutneys.', '180.00', 'menu_items/spice-masala-dosa.jpg'),
        ],
    },
    {
        'name': 'Pizza Paradise', 'cuisine': 'Pizza and Italian',
        'description': 'Hand stretched pizzas, bubbling cheese and comforting Italian favourites from our stone oven.',
        'address': '42 Riverside Avenue, Pune', 'phone': '020-5550-0102',
        'image': 'restaurants/pizza-paradise.jpg',
        'items': [
            ('Margherita Pizza', 'Pizza', 'Classic tomato sauce, mozzarella and fresh basil on a crisp, airy crust.', '299.00', 'menu_items/pizza-margherita.jpg'),
            ('Farmhouse Pizza', 'Pizza', 'A generous garden topping of capsicum, onion, mushroom and tomato.', '399.00', 'menu_items/pizza-farmhouse.jpg'),
            ('Paneer Tikka Pizza', 'Pizza', 'Smoky paneer tikka, peppers and onion with a spiced creamy sauce.', '429.00', 'menu_items/pizza-paneer-tikka.jpg'),
            ('Garlic Bread', 'Sides', 'Oven toasted garlic bread with herbs and a golden cheese topping.', '169.00', 'menu_items/pizza-garlic-bread.jpg'),
            ('Cheese Burst Pizza', 'Pizza', 'A crowd favourite with a soft crust filled with molten cheese.', '449.00', 'menu_items/pizza-cheese-burst.jpg'),
            ('Pasta Alfredo', 'Pasta', 'Penne tossed in a creamy parmesan sauce with herbs and cracked pepper.', '329.00', 'menu_items/pizza-pasta-alfredo.jpg'),
        ],
    },
    {
        'name': 'Burger House', 'cuisine': 'Burgers and fast food',
        'description': 'Juicy griddled patties, crisp sides and satisfying wraps made fresh to order.',
        'address': '7 Market Square, Pune', 'phone': '020-5550-0103',
        'image': 'restaurants/burger-house.jpg',
        'items': [
            ('Classic Veg Burger', 'Burgers', 'A crisp vegetable patty with lettuce, tomato and house burger sauce.', '159.00', 'menu_items/burger-classic-veg.jpg'),
            ('Cheese Burger', 'Burgers', 'A grilled patty topped with melted cheddar, onion and tangy sauce.', '199.00', 'menu_items/burger-cheese.jpg'),
            ('Crispy Paneer Burger', 'Burgers', 'Crunchy spiced paneer, fresh slaw and a creamy mint dressing.', '229.00', 'menu_items/burger-crispy-paneer.jpg'),
            ('French Fries', 'Sides', 'Golden skin-on fries, lightly salted and served hot.', '99.00', 'menu_items/burger-french-fries.jpg'),
            ('Peri Peri Fries', 'Sides', 'Crisp fries dusted with our lively peri peri seasoning.', '129.00', 'menu_items/burger-peri-peri-fries.jpg'),
            ('Veg Wrap', 'Wraps', 'A toasted flatbread wrap filled with grilled vegetables and herb mayo.', '179.00', 'menu_items/burger-veg-wrap.jpg'),
        ],
    },
    {
        'name': 'Wok Express', 'cuisine': 'Chinese and Asian',
        'description': 'Fast, fresh wok cooking with bright sauces, crunchy vegetables and Asian-inspired favourites.',
        'address': '105 Central Boulevard, Pune', 'phone': '020-5550-0104',
        'image': 'restaurants/wok-express.jpg',
        'items': [
            ('Hakka Noodles', 'Noodles', 'Wok tossed noodles with cabbage, peppers, spring onion and soy.', '210.00', 'menu_items/wok-hakka-noodles.jpg'),
            ('Veg Manchurian', 'Asian mains', 'Crisp vegetable dumplings coated in a savoury Indo-Chinese sauce.', '225.00', 'menu_items/wok-veg-manchurian.jpg'),
            ('Fried Rice', 'Rice', 'Fluffy rice stir fried with vegetables, garlic and spring onion.', '195.00', 'menu_items/wok-fried-rice.jpg'),
            ('Spring Rolls', 'Starters', 'Crisp pastry rolls filled with seasoned vegetables and served with dip.', '180.00', 'menu_items/wok-spring-rolls.jpg'),
            ('Chilli Paneer', 'Asian mains', 'Paneer tossed with peppers, onion and a punchy chilli garlic glaze.', '245.00', 'menu_items/wok-chilli-paneer.jpg'),
            ('Schezwan Noodles', 'Noodles', 'Noodles wok tossed in a bold, house-made Schezwan chilli sauce.', '225.00', 'menu_items/wok-schezwan-noodles.jpg'),
        ],
    },
    {
        'name': 'Royal Thali', 'cuisine': 'Gujarati and North Indian',
        'description': 'A homestyle celebration of Gujarati comfort food and hearty North Indian favourites.',
        'address': '26 Heritage Lane, Pune', 'phone': '020-5550-0105',
        'image': 'restaurants/royal-thali.jpg',
        'items': [
            ('Gujarati Thali', 'Thalis', 'A complete meal with seasonal shaak, dal, rice, rotli, farsan and a sweet.', '325.00', 'menu_items/thali-gujarati.jpg'),
            ('Punjabi Thali', 'Thalis', 'A satisfying spread of paneer curry, dal, rice, naan, salad and dessert.', '349.00', 'menu_items/thali-punjabi.jpg'),
            ('Paneer Sabzi', 'Indian mains', 'Fresh paneer and vegetables in a warmly spiced tomato gravy.', '265.00', 'menu_items/thali-paneer-sabzi.jpg'),
            ('Jeera Rice', 'Rice', 'Steamed basmati rice tempered with toasted cumin and fresh coriander.', '145.00', 'menu_items/thali-jeera-rice.jpg'),
            ('Roti', 'Breads', 'Soft whole wheat tandoor roti, served warm.', '30.00', 'menu_items/thali-roti.jpg'),
            ('Khaman Dhokla', 'Snacks', 'Soft, airy Gujarati gram flour cakes finished with mustard and curry leaves.', '120.00', 'menu_items/thali-khaman-dhokla.jpg'),
        ],
    },
    {
        'name': 'Sweet Treats Cafe', 'cuisine': 'Desserts and beverages',
        'description': 'A cosy cafe for celebration cakes, rich chocolate desserts, chilled coffee and little treats.',
        'address': '3 Blossom Street, Pune', 'phone': '020-5550-0106',
        'image': 'restaurants/sweet-treats-cafe.jpg',
        'items': [
            ('Chocolate Brownie', 'Desserts', 'A fudgy chocolate brownie with a delicate crackly top.', '145.00', 'menu_items/sweet-chocolate-brownie.jpg'),
            ('Chocolate Cake', 'Cakes', 'Moist chocolate sponge layered with smooth chocolate ganache.', '185.00', 'menu_items/sweet-chocolate-cake.jpg'),
            ('Red Velvet Cake', 'Cakes', 'Tender red velvet sponge with a light cream cheese frosting.', '195.00', 'menu_items/sweet-red-velvet-cake.jpg'),
            ('Cold Coffee', 'Beverages', 'Chilled coffee blended with milk and a touch of sweetness.', '150.00', 'menu_items/sweet-cold-coffee.jpg'),
            ('Cheesecake', 'Desserts', 'Creamy baked cheesecake on a buttery biscuit base.', '220.00', 'menu_items/sweet-cheesecake.jpg'),
            ('Vanilla Ice Cream', 'Desserts', 'Two scoops of smooth vanilla bean ice cream.', '110.00', 'menu_items/sweet-vanilla-ice-cream.jpg'),
        ],
    },
]

PHOTO_IDS = {
    'the-spice-garden': '1504674900247-0877df9cc836',
    'pizza-paradise': '1513104890138-7c749659a591',
    'burger-house': '1568901346375-23c9450c58cd',
    'wok-express': '1569718212165-3a8278d5f624',
    'royal-thali': '1680359873864-43e89bf248ac',
    'sweet-treats-cafe': '1653672669025-4616d3af2d06',
    'spice-paneer-butter-masala': '1565557623262-b51c2513a641',
    'spice-veg-biryani': '1589302168068-964664d93dc0',
    'spice-butter-naan': '1603894584373-5ac82b2ae398',
    'spice-dal-tadka': '1546833999-b9f581a1996d',
    'spice-chole-bhature': '1626777552726-4a6b54c97e46',
    'spice-masala-dosa': '1668236543090-82eba5ee5976',
    'pizza-margherita': '1574071318508-1cdbab80d002',
    'pizza-farmhouse': '1571407970349-bc81e7e96d47',
    'pizza-paneer-tikka': '1579751626657-72bc17010498',
    'pizza-garlic-bread': '1556008531-57e6eefc7be4',
    'pizza-cheese-burst': '1571997478779-2adcbbe9ab2f',
    'pizza-pasta-alfredo': '1473093295043-cdd812d0e601',
    'burger-classic-veg': '1550547660-d9450f859349',
    'burger-cheese': '1553979459-d2229ba7433b',
    'burger-crispy-paneer': '1561758033-d89a9ad46330',
    'burger-french-fries': '1573080496219-bb080dd4f877',
    'burger-peri-peri-fries': '1630384060421-cb20d0e0649d',
    'burger-veg-wrap': '1626700051175-6818013e1d4f',
    'wok-hakka-noodles': '1585032226651-759b368d7246',
    'wok-veg-manchurian': '1563245372-f21724e3856d',
    'wok-fried-rice': '1512003867696-6d5ce6835040',
    'wok-spring-rolls': '1552611052-33e04de081de',
    'wok-chilli-paneer': '1690401767645-595de0e0e5f8',
    'wok-schezwan-noodles': '1713810980083-229ca8c818c3',
    'thali-gujarati': '1680993032090-1ef7ea9b51e5',
    'thali-punjabi': '1567337710282-00832b415979',
    'thali-paneer-sabzi': '1701579231378-3726490a407b',
    'thali-jeera-rice': '1601050690597-df0568f70950',
    'thali-roti': '1509440159596-0249088772ff',
    'thali-khaman-dhokla': '1603894584373-5ac82b2ae398',
    'sweet-chocolate-brownie': '1578985545062-69928b1d9587',
    'sweet-chocolate-cake': '1563729784474-d77dbb933a9e',
    'sweet-red-velvet-cake': '1700224643955-634f6f11418a',
    'sweet-cold-coffee': '1499636136210-6f4ee915583e',
    'sweet-cheesecake': '1565958011703-44f9829ba187',
    'sweet-vanilla-ice-cream': '1563805042-7684c019e1cb',
}


class Command(BaseCommand):
    help = 'Create or update FreshBite sample restaurants, menu items, and their local photos.'

    def handle(self, *args, **options):
        missing_images = []
        for restaurant_data in RESTAURANTS:
            image_paths = [restaurant_data['image']]
            image_paths.extend(item[4] for item in restaurant_data['items'])
            for image_path in image_paths:
                destination = Path(settings.MEDIA_ROOT) / image_path
                if destination.is_file() and destination.stat().st_size > 5000:
                    continue
                destination.parent.mkdir(parents=True, exist_ok=True)
                image_slug = Path(image_path).stem
                photo_id = PHOTO_IDS.get(image_slug)
                if not photo_id:
                    missing_images.append(image_path)
                    continue
                image_url = f'https://images.unsplash.com/photo-{photo_id}?auto=format&fit=crop&w=900&q=82'
                try:
                    request = Request(image_url, headers={'User-Agent': 'FreshBite sample data downloader'})
                    with urlopen(request, timeout=30) as response:
                        image_data = response.read()
                    if len(image_data) < 5000:
                        raise ValueError('downloaded file was unexpectedly small')
                    destination.write_bytes(image_data)
                except (OSError, URLError, ValueError) as error:
                    missing_images.append(f'{image_path} ({error})')
        if missing_images:
            raise CommandError('Required local image files are missing: ' + ', '.join(missing_images))

        restaurant_created = 0
        restaurant_updated = 0
        menu_created = 0
        menu_updated = 0

        for restaurant_data in RESTAURANTS:
            restaurant, created = Restaurant.objects.update_or_create(
                name=restaurant_data['name'],
                defaults={
                    'cuisine': restaurant_data['cuisine'],
                    'description': restaurant_data['description'],
                    'address': restaurant_data['address'],
                    'phone': restaurant_data['phone'],
                    'image': restaurant_data['image'],
                    'is_active': True,
                },
            )
            restaurant_created += int(created)
            restaurant_updated += int(not created)

            for name, category, description, price, image_path in restaurant_data['items']:
                _, created = MenuItem.objects.update_or_create(
                    restaurant=restaurant,
                    name=name,
                    defaults={
                        'category': category,
                        'description': description,
                        'price': price,
                        'image': image_path,
                        'is_available': True,
                    },
                )
                menu_created += int(created)
                menu_updated += int(not created)

        self.stdout.write(self.style.SUCCESS(
            f'Restaurants: {restaurant_created} created, {restaurant_updated} updated. '
            f'Menu items: {menu_created} created, {menu_updated} updated.'
        ))
