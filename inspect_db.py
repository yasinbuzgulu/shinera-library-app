import sys
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from clients.models import Client, Domain
domains = list(Domain.objects.all().values('domain', 'tenant__schema_name'))
print(f"DOMAINS: {domains}")
