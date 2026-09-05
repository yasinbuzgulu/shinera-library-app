import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from library.models import Book, BookImage
from clients.models import Client as TenantClient, Domain

tenant, _ = TenantClient.objects.get_or_create(schema_name='public', defaults={'name': 'Public Tenant'})
Domain.objects.update_or_create(domain='testserver', defaults={'tenant': tenant, 'is_primary': True})

client = Client()
client.login(username="testuser", password="password")
response = client.get("/")
print("Response status:", response.status_code)
