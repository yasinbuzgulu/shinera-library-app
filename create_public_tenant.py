import sys
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

try:
    from clients.models import Client, Domain
    
    if not Client.objects.filter(schema_name='public').exists():
        tenant = Client(schema_name='public', name='Shinera Public')
        tenant.save()

        domain = Domain(domain='127.0.0.1', tenant=tenant, is_primary=True)
        domain.save()
        
        domain2 = Domain(domain='localhost', tenant=tenant, is_primary=False)
        domain2.save()
        print("SUCCESS: Public tenant created.")
    else:
        print("SUCCESS: Public tenant already exists.")
except Exception as e:
    print(f"ERROR: {e}")
