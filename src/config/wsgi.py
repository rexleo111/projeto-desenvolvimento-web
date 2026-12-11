"""
WSGI config for config project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os
import sys
import tempfile
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent.parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()

if os.environ.get('VERCEL'):
    db_path = Path(tempfile.gettempdir()) / 'db.sqlite3'
    if not db_path.exists() or db_path.stat().st_size == 0:
        from django.core.management import call_command

        call_command('migrate', verbosity=0)
        if os.environ.get('DJANGO_DEMO_PASSWORD'):
            call_command('carregar_dados_demo', verbosity=0)

app = application
