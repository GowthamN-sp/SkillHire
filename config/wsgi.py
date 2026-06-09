# config/wsgi.py  (update this file)
# ══════════════════════════════════════════════════════════════
import os
from django.core.wsgi import get_wsgi_application

# In production (Render), DJANGO_SETTINGS_MODULE is set as an env var.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.prod')

application = get_wsgi_application()