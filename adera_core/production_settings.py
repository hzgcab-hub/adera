from .settings import *

DEBUG = False
ALLOWED_HOSTS = ['yourusername.pythonanywhere.com', 'yourdomain.com']

# Security settings
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True