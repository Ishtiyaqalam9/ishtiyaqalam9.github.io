"""Vercel build hook: prepare the production database.

Vercel runs this after installing dependencies (configured in pyproject.toml).
It is never used for local development.
"""
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django  # noqa: E402

django.setup()

from django.contrib.auth import get_user_model  # noqa: E402
from django.core.management import call_command  # noqa: E402

call_command("migrate", interactive=False)
call_command("seed_demo")

username = os.environ.get("DJANGO_ADMIN_USERNAME", "").strip()
password = os.environ.get("DJANGO_ADMIN_PASSWORD", "").strip()
if username and password:
    User = get_user_model()
    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(
            username=username,
            email=os.environ.get("DJANGO_ADMIN_EMAIL", ""),
            password=password,
        )
        print(f"Created admin user: {username}")
