#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
from pathlib import Path


def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

    # Local convenience: load .env / Vercel's .env.local when available.
    try:
        from dotenv import load_dotenv

        base = Path(__file__).resolve().parent
        load_dotenv(base / ".env")
        load_dotenv(base / ".env.local")
    except ImportError:
        pass

    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
