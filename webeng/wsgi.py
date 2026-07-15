"""WSGI config for the WebEng movie booking project."""

import os

from django.core.wsgi import get_wsgi_application


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "webeng.settings")

application = get_wsgi_application()
