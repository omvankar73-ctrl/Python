from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from listings.models import Booking, Locality, PG


class MyBookingsTests(TestCase):
    def setUp(self):
        self.tenant = User.objects.create_user(username='tenant_test', password='test-password')
        self.other_tenant = User.objects.create_user(username='other_test', password='test-password')
        self.locality = Locality.objects.create(name='Navrangpura', city='Ahmedabad')
        self.paid_pg = PG.objects.create(
            name='Paid House', locality=self.locality, monthly_rent=8000,
            gender_type='Any', available_beds=2,
        )
        self.pending_pg = PG.objects.create(
            name='Pending House', locality=self.locality, monthly_rent=9000,
            gender_type='Any', available_beds=1,
        )
        self.paid_booking = Booking.objects.create(
            tenant=self.tenant, pg=self.paid_pg, token_amount=1000, status=Booking.STATUS_PAID,
        )
        self.pending_booking = Booking.objects.create(
            tenant=self.tenant, pg=self.pending_pg, token_amount=1000,
            status=Booking.STATUS_PENDING,
        )
        Booking.objects.create(
            tenant=self.other_tenant, pg=self.paid_pg, token_amount=1000,
            status=Booking.STATUS_PAID,
        )
        Booking.objects.filter(pk=self.paid_booking.pk).update(
            created_at=timezone.now() - timedelta(days=1)
        )
        Booking.objects.filter(pk=self.pending_booking.pk).update(created_at=timezone.now())

    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(reverse('my_bookings'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('my_bookings')}")

    def test_user_sees_only_own_bookings_newest_first_and_with_details(self):
        self.client.force_login(self.tenant)
        response = self.client.get(reverse('my_bookings'))

        self.assertEqual(response.status_code, 200)
        bookings = list(response.context['bookings'])
        self.assertEqual(
            [booking.pk for booking in bookings],
            [self.pending_booking.pk, self.paid_booking.pk],
        )
        self.assertContains(response, 'Pending House')
        self.assertContains(response, 'Paid House')
        self.assertContains(response, 'Navrangpura, Ahmedabad')
        self.assertContains(response, '₹1000')
        self.assertContains(response, 'Pending')
        self.assertContains(response, 'Paid')
        self.assertNotContains(response, 'other_test')

    def test_my_bookings_navbar_link_is_only_shown_when_logged_in(self):
        response = self.client.get('/')
        self.assertNotContains(response, 'My bookings')

        self.client.force_login(self.tenant)
        response = self.client.get('/')
        self.assertContains(response, reverse('my_bookings'))
        self.assertContains(response, 'My bookings')


class BookingAdminTests(TestCase):
    def setUp(self):
        self.tenant = User.objects.create_user(username='tenant_test', password='test-password')
        self.admin = User.objects.create_superuser(
            username='admin_test', email='admin@example.com', password='test-password'
        )
        locality = Locality.objects.create(name='Test Locality', city='Ahmedabad')
        self.paid_pg = PG.objects.create(
            name='Searchable Meadow PG', locality=locality, monthly_rent=8000,
            gender_type='Any', available_beds=1,
        )
        self.pending_pg = PG.objects.create(
            name='Pending Admin PG', locality=locality, monthly_rent=8500,
            gender_type='Any', available_beds=1,
        )
        Booking.objects.create(
            tenant=self.tenant, pg=self.paid_pg, token_amount=1000, status=Booking.STATUS_PAID,
        )
        Booking.objects.create(
            tenant=self.tenant, pg=self.pending_pg, token_amount=1000,
            status=Booking.STATUS_PENDING,
        )
        self.client.force_login(self.admin)
        self.changelist_url = reverse('admin:listings_booking_changelist')

    def test_booking_admin_list_filter_and_search(self):
        response = self.client.get(self.changelist_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Searchable Meadow PG')
        self.assertContains(response, 'Pending Admin PG')

        response = self.client.get(self.changelist_url, {'status__exact': 'paid'})
        self.assertContains(response, 'Searchable Meadow PG')
        self.assertNotContains(response, 'Pending Admin PG')

        response = self.client.get(self.changelist_url, {'q': 'tenant_test'})
        self.assertContains(response, 'Searchable Meadow PG')
        self.assertContains(response, 'Pending Admin PG')

        response = self.client.get(self.changelist_url, {'q': 'Searchable Meadow PG'})
        self.assertContains(response, 'Searchable Meadow PG')
        self.assertNotContains(response, 'Pending Admin PG')
