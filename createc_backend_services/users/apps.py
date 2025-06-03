import contextlib

from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class UsersConfig(AppConfig):
    name = "createc_backend_services.users"
    verbose_name = _("Users")

    def ready(self):
        with contextlib.suppress(ImportError):
            import createc_backend_services.users.signals  # noqa: F401
