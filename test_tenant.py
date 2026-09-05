import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from django_tenants.models import TenantMixin
print([f.name for f in TenantMixin._meta.fields])
