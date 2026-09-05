import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from clients.models import Client, Domain

tenant, created = Client.objects.get_or_create(schema_name='shinera', defaults={'name': 'Shinera Main Tenant'})
print("Tenant 'shinera' created:", created)

# Move domains to the new tenant
d1, _ = Domain.objects.update_or_create(domain='shinera-library-app.onrender.com', defaults={'tenant': tenant, 'is_primary': True})
d2, _ = Domain.objects.update_or_create(domain='shinera.duckdns.org', defaults={'tenant': tenant, 'is_primary': False})
print("Domains moved to 'shinera' schema")
