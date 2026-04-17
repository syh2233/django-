import tempfile
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings

from bookings.models import Booking
from .models import Attraction, Category


User = get_user_model()


PNG_1X1 = (
    b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01'
    b'\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\nIDATx\x9cc`\x00'
    b'\x00\x00\x02\x00\x01\xe2!\xbc3\x00\x00\x00\x00IEND\xaeB`\x82'
)


@override_settings(MEDIA_ROOT=tempfile.gettempdir())
class HotAttractionOrderingTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name='c1',
            slug='c1',
            description='d',
        )
        self.user1 = User.objects.create_user(username='u1', password='pw', email='u1@example.com')
        self.user2 = User.objects.create_user(username='u2', password='pw', email='u2@example.com')

        self.a = Attraction.objects.create(
            name='A',
            slug='a',
            description='d',
            category=self.category,
            location='loc',
            adult_price=Decimal('100.00'),
            child_price=Decimal('50.00'),
            student_price=Decimal('80.00'),
            min_price=Decimal('50.00'),
            max_capacity=100,
            opening_hours='09:00-18:00',
            image=SimpleUploadedFile('a.png', PNG_1X1, content_type='image/png'),
            view_count=10,
            rating=Decimal('4.50'),
            is_active=True,
        )
        self.b = Attraction.objects.create(
            name='B',
            slug='b',
            description='d',
            category=self.category,
            location='loc',
            adult_price=Decimal('100.00'),
            child_price=Decimal('50.00'),
            student_price=Decimal('80.00'),
            min_price=Decimal('50.00'),
            max_capacity=100,
            opening_hours='09:00-18:00',
            image=SimpleUploadedFile('b.png', PNG_1X1, content_type='image/png'),
            view_count=999,
            rating=Decimal('4.80'),
            is_active=True,
        )
        self.c = Attraction.objects.create(
            name='C',
            slug='c',
            description='d',
            category=self.category,
            location='loc',
            adult_price=Decimal('100.00'),
            child_price=Decimal('50.00'),
            student_price=Decimal('80.00'),
            min_price=Decimal('50.00'),
            max_capacity=100,
            opening_hours='09:00-18:00',
            image=SimpleUploadedFile('c.png', PNG_1X1, content_type='image/png'),
            view_count=0,
            rating=Decimal('4.00'),
            is_active=True,
        )

        # A: 2 bookings; B: 1 booking; C: 0 booking
        Booking.objects.create(
            user=self.user1,
            attraction=self.a,
            visit_date='2025-12-30',
            adult_count=1,
            child_count=0,
            student_count=0,
            total_price=Decimal('100.00'),
            status='confirmed',
            contact_phone='',
            contact_email='u1@example.com',
        )
        Booking.objects.create(
            user=self.user2,
            attraction=self.a,
            visit_date='2025-12-31',
            adult_count=1,
            child_count=0,
            student_count=0,
            total_price=Decimal('100.00'),
            status='confirmed',
            contact_phone='',
            contact_email='u2@example.com',
        )
        Booking.objects.create(
            user=self.user1,
            attraction=self.b,
            visit_date='2025-12-29',
            adult_count=1,
            child_count=0,
            student_count=0,
            total_price=Decimal('100.00'),
            status='confirmed',
            contact_phone='',
            contact_email='u1@example.com',
        )

    def test_hot_ordering_prefers_booking_count_then_views(self):
        ids = list(Attraction.objects.hot().values_list('id', flat=True)[:3])
        self.assertEqual(ids, [self.a.id, self.b.id, self.c.id])

