# accounts/apps.py
# Django calls ready() when the app loads — we use it to connect our signals.

from django.apps import AppConfig


class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        import accounts.signals  # noqa — just needs to be imported to register