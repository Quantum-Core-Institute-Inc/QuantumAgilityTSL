"""Environment-based database configuration.

Selects PostgreSQL when DATABASE_URL or POSTGRES_* variables are present.
Falls back to SQLite for local development.
"""
import os
from urllib.parse import urlparse

def database_settings() -> dict:
    """Return a Django-compatible DATABASES['default'] dict."""
    url = os.environ.get("DATABASE_URL")
    if url:
        parsed = urlparse(url)
        return {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": parsed.path.lstrip("/"),
            "USER": parsed.username or "",
            "PASSWORD": parsed.password or "",
            "HOST": parsed.hostname or "",
            "PORT": parsed.port or "",
        }

    if os.environ.get("POSTGRES_HOST"):
        return {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.environ.get("POSTGRES_DB", "quantumagility"),
            "USER": os.environ.get("POSTGRES_USER", "quantumagility"),
            "PASSWORD": os.environ.get("POSTGRES_PASSWORD", ""),
            "HOST": os.environ["POSTGRES_HOST"],
            "PORT": os.environ.get("POSTGRES_PORT", "5432"),
        }

    return {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": os.environ.get("SQLITE_PATH", "db.sqlite3"),
    }
