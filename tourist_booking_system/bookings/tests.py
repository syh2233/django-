import tempfile
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import IntegrityError
from django.test import TestCase, override_settings
from django.urls import reverse

from attractions.models import Attraction, Category
from .models import Booking


User = get_user_model()


@override_settings(MEDIA_ROOT=tempfile.gettempdir())
class BookingDuplicateConstraintTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='u1',
            password='pw',
            email='u1@example.com',
        )
        self.category = Category.objects.create(
            name='c1',
            slug='c1',
            description='d',
        )
        self.attraction = Attraction.objects.create(
            name='a1',
            slug='a1',
            description='d',
            category=self.category,
            location='loc',
            adult_price=Decimal('100.00'),
            child_price=Decimal('50.00'),
            student_price=Decimal('80.00'),
            min_price=Decimal('50.00'),
            max_capacity=100,
            opening_hours='09:00-18:00',
            image=SimpleUploadedFile(
                'test.png',
                (
                    b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01'
                    b'\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\nIDATx\x9cc`\x00'
                    b'\x00\x00\x02\x00\x01\xe2!\xbc3\x00\x00\x00\x00IEND\xaeB`\x82'
                ),
                content_type='image/png',
            ),
            is_active=True,
        )

    def test_unique_constraint_prevents_duplicate_confirmed(self):
        Booking.objects.create(
            user=self.user,
            attraction=self.attraction,
            visit_date='2025-12-31',
            adult_count=1,
            child_count=0,
            student_count=0,
            total_price=Decimal('100.00'),
            status='confirmed',
            contact_phone='',
            contact_email='u1@example.com',
        )

        with self.assertRaises(IntegrityError):
            Booking.objects.create(
                user=self.user,
                attraction=self.attraction,
                visit_date='2025-12-31',
                adult_count=1,
                child_count=0,
                student_count=0,
                total_price=Decimal('100.00'),
                status='confirmed',
                contact_phone='',
                contact_email='u1@example.com',
            )

    def test_create_booking_redirects_to_existing_booking(self):
        existing = Booking.objects.create(
            user=self.user,
            attraction=self.attraction,
            visit_date='2025-12-31',
            adult_count=1,
            child_count=0,
            student_count=0,
            total_price=Decimal('100.00'),
            status='confirmed',
            contact_phone='',
            contact_email='u1@example.com',
        )

        self.client.force_login(self.user)
        resp = self.client.post(
            reverse('bookings:create', args=[self.attraction.id]),
            data={
                'visit_date': '2025-12-31',
                'adult_count': '1',
                'child_count': '0',
                'student_count': '0',
            },
        )

        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp['Location'], reverse('bookings:detail', args=[existing.id]))
