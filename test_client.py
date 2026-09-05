import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.test import Client
c = Client()
try:
    response = c.get('/', HTTP_HOST='localhost:8000')
    print("STATUS:", response.status_code)
    print("REDIRECT URL:" if response.status_code in (301, 302) else "CONTENT:", response.url if response.status_code in (301, 302) else response.content[:200])
except Exception as e:
    print("EXCEPTION:", repr(e))
