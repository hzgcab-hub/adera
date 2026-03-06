"""
WSGI config for adera_core project.
"""

import os
import sys
from django.core.wsgi import get_wsgi_application

# Add your project directory to Python path
path = '/home/redwanporfolio/adera_project'
if path not in sys.path:
    sys.path.append(path)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'adera_core.settings')

application = get_wsgi_application()