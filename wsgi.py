"""
WSGI config for Act3 project.
"""
import os
from django.core.wsgi import get_wsgi_application


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Act3.settings')

application = get_wsgi_application()
