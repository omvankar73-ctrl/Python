import os
from types import SimpleNamespace
from unittest.mock import patch

import stripe
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Booking, Locality, PG


class BookingFlowTests(TestCase):
    def setUp(self):
        self.tenant = User.objects.create_user(username='tenant', password='test-password')
        self.other_tenant = User.objects.create_user(username='other', password='test-password')
        self.locality = Locality.objects.create(name='Navrangpura', city='Ahmedabad')
        self.pg = PG.objects.create(
            name='Test PG', locality=self.locality, monthly_rent=8000,
            gender_type='Any', available_beds=1,
        )

    def make_booking(self, tenant=None, status=Booking.STATUS_PENDING, session_id=''):
        return Booking.objects.create(
            tenant=tenant or self.tenant,
            pg=self.pg,
            token_amount=1000,
            status=status,
            stripe_session_id=session_id,
        )

    def test_anonymous_tenant_is_sent_to_login(self):
        response = self.client.post(reverse('book_pg', args=[self.pg.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/members/login/', response.url)
        self.assertEqual(Booking.objects.count(), 0)

    def test_logged_in_tenant_creates_pending_booking_without_reducing_beds(self):
        self.client.force_login(self.tenant)
        response = self.client.post(reverse('book_pg', args=[self.pg.pk]))
        booking = Booking.objects.get()
        self.assertRedirects(response, reverse('booking_detail', args=[booking.pk]))
        self.assertEqual(booking.status, Booking.STATUS_PENDING)
        self.assertEqual(booking.token_amount, 1000)
        self.pg.refresh_from_db()
        self.assertEqual(self.pg.available_beds, 1)

    def test_booking_requires_post_and_available_bed(self):
        self.client.force_login(self.tenant)
        response = self.client.get(reverse('book_pg', args=[self.pg.pk]))
        self.assertEqual(response.status_code, 405)
        self.pg.available_beds = 0
        self.pg.save(update_fields=['available_beds'])
        response = self.client.post(reverse('book_pg', args=[self.pg.pk]))
        self.assertRedirects(response, reverse('pg_detail', args=[self.pg.pk]))
        self.assertEqual(Booking.objects.count(), 0)

    def test_booking_detail_and_checkout_are_private_to_tenant(self):
        booking = self.make_booking()
        self.client.force_login(self.other_tenant)
        self.assertEqual(self.client.get(reverse('booking_detail', args=[booking.pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse('create_checkout', args=[booking.pk])).status_code, 404)

    @patch.dict(os.environ, {'STRIPE_SECRET_KEY': 'sk_test_' + ('x' * 40)})
    @patch('stripe.checkout.Session.create')
    def test_checkout_creates_test_session_for_pending_booking(self, create_session):
        booking = self.make_booking()
        create_session.return_value = SimpleNamespace(id='cs_test_new', url='https://checkout.stripe.test/session')
        self.client.force_login(self.tenant)
        response = self.client.post(reverse('create_checkout', args=[booking.pk]))
        self.assertRedirects(response, 'https://checkout.stripe.test/session', fetch_redirect_response=False)
        booking.refresh_from_db()
        self.assertEqual(booking.stripe_session_id, 'cs_test_new')
        params = create_session.call_args.kwargs
        self.assertEqual(params['mode'], 'payment')
        self.assertEqual(params['line_items'][0]['price_data']['unit_amount'], 100000)
        self.assertEqual(params['line_items'][0]['price_data']['currency'], 'inr')

    @patch.dict(os.environ, {'STRIPE_SECRET_KEY': 'sk_test_' + ('x' * 40)})
    @patch('stripe.checkout.Session.retrieve')
    def test_verified_success_reduces_beds_once_even_when_refreshed(self, retrieve_session):
        booking = self.make_booking(session_id='cs_test_paid')
        retrieve_session.return_value = SimpleNamespace(
            id='cs_test_paid', payment_status='paid', status='complete'
        )
        self.client.force_login(self.tenant)
        url = reverse('payment_success') + '?session_id=cs_test_paid'
        self.assertEqual(self.client.get(url).status_code, 302)
        self.assertEqual(self.client.get(url).status_code, 302)
        booking.refresh_from_db()
        self.pg.refresh_from_db()
        self.assertEqual(booking.status, Booking.STATUS_PAID)
        self.assertEqual(self.pg.available_beds, 0)

    @patch.dict(os.environ, {'STRIPE_SECRET_KEY': 'sk_test_' + ('x' * 40)})
    @patch('stripe.checkout.Session.retrieve')
    def test_verified_payment_never_makes_bed_count_negative(self, retrieve_session):
        booking = self.make_booking(session_id='cs_test_no_beds')
        self.pg.available_beds = 0
        self.pg.save(update_fields=['available_beds'])
        retrieve_session.return_value = SimpleNamespace(
            id='cs_test_no_beds', payment_status='paid', status='complete'
        )
        self.client.force_login(self.tenant)
        self.client.get(reverse('payment_success') + '?session_id=cs_test_no_beds')
        booking.refresh_from_db()
        self.pg.refresh_from_db()
        self.assertEqual(booking.status, Booking.STATUS_FAILED)
        self.assertEqual(self.pg.available_beds, 0)

    def test_cancel_does_not_change_booking_or_beds(self):
        booking = self.make_booking()
        self.client.force_login(self.tenant)
        response = self.client.get(reverse('payment_cancel', args=[booking.pk]))
        self.assertRedirects(
            response,
            reverse('booking_detail', args=[booking.pk]) + '?payment=cancelled',
        )
        booking.refresh_from_db()
        self.pg.refresh_from_db()
        self.assertEqual(booking.status, Booking.STATUS_PENDING)
        self.assertEqual(self.pg.available_beds, 1)


class PGImageTemplateTests(TestCase):
    def setUp(self):
        self.locality = Locality.objects.create(name='Navrangpura', city='Ahmedabad')
        self.pg = PG.objects.create(
            name='Image Test PG',
            locality=self.locality,
            monthly_rent=8000,
            gender_type='Any',
            available_beds=2,
            latitude=23.0275,
            longitude=72.5594,
        )

    def test_default_image_appears_on_home_search_detail_and_nearby(self):
        urls = [
            '/',
            '/search/',
            f'/pgs/{self.pg.pk}/',
            '/nearby/?lat=23.0275&lng=72.5594&radius_km=1',
        ]
        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertRegex(
                    response.content.decode(),
                    r'listings/images/pg/(bedroom-window|living-room|shared-bunk-room|bedroom-bright|kitchen-modern|hostel-dorm|bathroom-modern|study-room|bedroom-warm|kitchen-student-home)\.jpg',
                )

    def test_uploaded_photo_url_takes_priority_over_default(self):
        self.pg.photo = 'pg_photos/uploaded-room.jpg'
        self.pg.save(update_fields=['photo'])
        response = self.client.get(f'/pgs/{self.pg.pk}/')
        self.assertContains(response, '/media/pg_photos/uploaded-room.jpg')
        for default_image in (
            'bedroom-window.jpg', 'living-room.jpg', 'shared-bunk-room.jpg',
            'bedroom-bright.jpg', 'kitchen-modern.jpg', 'hostel-dorm.jpg',
            'bathroom-modern.jpg', 'study-room.jpg', 'bedroom-warm.jpg',
            'kitchen-student-home.jpg',
        ):
            self.assertNotContains(response, f'listings/images/pg/{default_image}')
