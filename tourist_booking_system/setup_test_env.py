import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourist_booking_system.settings')
django.setup()

from django.contrib.auth import get_user_model
from attractions.models import Attraction, Category
from bookings.models import Booking
from django.utils import timezone
import datetime

User = get_user_model()

def setup():
    # 1. Create Normal User
    if not User.objects.filter(username='testuser').exists():
        User.objects.create_user('testuser', 'test@example.com', 'testpass123')
        print("Created user: testuser")
    else:
        u = User.objects.get(username='testuser')
        u.set_password('testpass123')
        u.save()
        print("Updated user: testuser")

    # 2. Create Admin User
    if not User.objects.filter(username='adminuser').exists():
        User.objects.create_superuser('adminuser', 'admin@example.com', 'adminpass123')
        print("Created admin: adminuser")
    else:
        u = User.objects.get(username='adminuser')
        u.set_password('adminpass123')
        u.is_staff = True
        u.is_superuser = True
        u.save()
        print("Updated admin: adminuser")

    # 3. Ensure Category Exists
    cat, _ = Category.objects.get_or_create(name='自然风光', defaults={'slug': 'natural-scenery'})
    
    # 4. Ensure Attraction Exists (Huangshan)
    if not Attraction.objects.filter(name='黄山风景区').exists():
        Attraction.objects.create(
            name='黄山风景区',
            slug='huangshan-mountain',
            category=cat,
            description='黄山归来不看岳',
            location='安徽省黄山市',
            adult_price=190,
            max_capacity=5000,
            opening_hours='06:00-17:00',
            is_active=True
        )
        print("Created attraction: Huangshan")

if __name__ == '__main__':
    setup()
