from decimal import Decimal
from unittest.mock import mock_open, patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import CustomerProfile, MenuItem, Order, OrderItem, Restaurant


class FreshBiteFlowTests(TestCase):
    def setUp(self):
        self.restaurant = Restaurant.objects.create(
            name='Test Kitchen', cuisine='Indian', description='Fresh food', address='Main Street', phone='1234567890'
        )
        self.other_restaurant = Restaurant.objects.create(
            name='Other Kitchen', cuisine='Italian', description='More food', address='High Street', phone='1234567890'
        )
        self.item = MenuItem.objects.create(
            restaurant=self.restaurant, name='Soup', description='Hot soup', price=Decimal('100.00')
        )
        self.other_item = MenuItem.objects.create(
            restaurant=self.other_restaurant, name='Pasta', description='Pasta', price=Decimal('150.00')
        )
        self.user = User.objects.create_user('fresh@example.com', 'fresh@example.com', 'FreshBitePass123!')
        CustomerProfile.objects.create(user=self.user, phone='9876543210')

    def test_public_browsing_and_authentication(self):
        response = self.client.get(reverse('myapp:home'))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'navbar__cart')
        self.assertEqual(self.client.get(reverse('myapp:restaurants')).status_code, 200)
        self.assertEqual(self.client.get(reverse('myapp:menu'), {'restaurant': self.restaurant.pk}).status_code, 200)
        product_url = reverse('myapp:food_detail') + f'?food={self.item.pk}'
        response = self.client.get(product_url)
        self.assertContains(response, 'Login to Order')
        self.assertNotContains(response, 'Add to Cart')
        response = self.client.get(reverse('myapp:login'), {'next': product_url})
        self.assertContains(response, 'Please login first to add items to your cart.')
        response = self.client.post(reverse('myapp:register'), {
            'name': 'New Customer', 'email': 'new@example.com', 'phone': '1234567890',
            'password': 'FreshBitePass123!', 'confirm_password': 'FreshBitePass123!',
        })
        self.assertRedirects(response, reverse('myapp:login'))
        self.assertTrue(User.objects.get(email='new@example.com').check_password('FreshBitePass123!'))
        response = self.client.post(reverse('myapp:login'), {
            'username': 'fresh@example.com', 'password': 'FreshBitePass123!', 'next': product_url,
        })
        self.assertRedirects(response, product_url)
        self.assertContains(self.client.get(reverse('myapp:home')), 'navbar__cart')
        self.assertEqual(self.client.post(reverse('myapp:logout')).status_code, 302)

    def test_anonymous_cart_actions_redirect_and_do_not_save_session_items(self):
        response = self.client.post(reverse('myapp:addcart'), {'item_id': self.item.pk, 'quantity': '1'})
        self.assertEqual(response.status_code, 302)
        response = self.client.get(response.url)
        self.assertContains(response, 'Please login first to add items to your cart.')
        protected_urls = [
            reverse('myapp:cart'), reverse('myapp:updatecart'), reverse('myapp:deletecart'),
            reverse('myapp:checkout'), reverse('myapp:placeorder'),
        ]
        for url in protected_urls:
            response = self.client.post(url, {'item_id': self.item.pk, 'quantity': '1'})
            self.assertEqual(response.status_code, 302, url)
            self.assertTrue(response.url.startswith(reverse('myapp:login')), response.url)
        self.assertNotIn('cart', self.client.session)

    def test_cart_single_restaurant_update_delete_and_checkout_order(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse('myapp:addcart'), {'item_id': self.item.pk, 'quantity': '2'})
        self.assertRedirects(response, reverse('myapp:cart'))
        response = self.client.post(reverse('myapp:addcart'), {'item_id': self.other_item.pk, 'quantity': '1'})
        self.assertContains(response, 'one restaurant at a time')
        response = self.client.post(reverse('myapp:updatecart'), {'action': 'update', f'quantity_{self.item.pk}': '1'})
        self.assertEqual(self.client.session['cart'][str(self.item.pk)], 1)
        response = self.client.post(reverse('myapp:updatecart'), {'action': 'update', f'quantity_{self.item.pk}': '3'})
        self.assertEqual(self.client.session['cart'][str(self.item.pk)], 3)
        self.assertEqual(response.status_code, 302)
        self.assertContains(self.client.get(reverse('myapp:cart')), 'Soup')
        self.assertEqual(self.client.get(reverse('myapp:checkout')).status_code, 200)
        order_data = {
            'full_name': 'Fresh Customer', 'phone': '9876543210', 'address': '10 Main Street',
            'city': 'Pune', 'state': 'Maharashtra', 'pincode': '411001', 'payment_method': 'cash',
        }
        with patch('myapp.views.send_mail'), patch('myapp.views.Path.open', mock_open()):
            response = self.client.post(reverse('myapp:placeorder'), order_data)
        order = Order.objects.get(customer=self.user)
        self.assertRedirects(response, reverse('myapp:thankyou', args=[order.pk]))
        self.assertEqual(order.total_amount, Decimal('355.00'))
        self.assertEqual(OrderItem.objects.get(order=order).quantity, 3)
        self.assertEqual(self.client.session['cart'], {})

        other_user = User.objects.create_user('other', password='FreshBitePass123!')
        self.client.force_login(other_user)
        self.assertEqual(self.client.get(reverse('myapp:orderdetail', args=[order.pk])).status_code, 404)

    def test_cart_delete_and_profile_form(self):
        self.client.force_login(self.user)
        self.client.post(reverse('myapp:addcart'), {'item_id': self.item.pk, 'quantity': '1'})
        self.client.post(reverse('myapp:deletecart'), {'item_id': self.item.pk})
        self.assertEqual(self.client.session['cart'], {})
        response = self.client.post(reverse('myapp:profile'), {'name': 'Changed Name', 'phone': '1112223333'})
        self.assertRedirects(response, reverse('myapp:profile'))
        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, 'Changed')
        self.assertEqual(self.user.customer_profile.phone, '1112223333')

    def test_cart_session_is_not_shared_between_accounts(self):
        self.client.force_login(self.user)
        self.client.post(reverse('myapp:addcart'), {'item_id': self.item.pk, 'quantity': '2'})
        second_user = User.objects.create_user('second@example.com', password='FreshBitePass123!')
        self.client.force_login(second_user)
        response = self.client.get(reverse('myapp:cart'))
        self.assertContains(response, 'Your cart is empty')
        self.assertEqual(self.client.session['cart'], {})
