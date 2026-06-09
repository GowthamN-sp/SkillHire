# ══════════════════════════════════════════════════════════════
# manage.py  (replace your existing manage.py completely)
# ══════════════════════════════════════════════════════════════
#!/usr/bin/env python
import os
import sys


def main():
    # Reads DJANGO_SETTINGS_MODULE from your .env (via python-decouple)
    # Falls back to dev settings if not set.
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.dev')

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()


# ══════════════════════════════════════════════════════════════
# config/wsgi.py  (update this file)
# ══════════════════════════════════════════════════════════════
import os
from django.core.wsgi import get_wsgi_application

# In production (Render), DJANGO_SETTINGS_MODULE is set as an env var.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.prod')

application = get_wsgi_application()