import sys
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from clients.models import Domain
d = Domain.objects.get(domain='yasbu3')
d.domain = 'yasbu3.localhost'
d.save()
print("Domain updated to yasbu3.localhost")
