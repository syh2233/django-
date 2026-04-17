import os
from pathlib import Path

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "tourist_booking_system.settings")

from django.conf import settings

BASE_DIR = Path(__file__).resolve().parent
settings.DATABASES["default"] = {
    "ENGINE": "django.db.backends.sqlite3",
    "NAME": str(BASE_DIR / "db.sqlite3"),
}

import django

django.setup()

from django.core.management import call_command

call_command("runserver", "127.0.0.1:8000", "--noreload")
