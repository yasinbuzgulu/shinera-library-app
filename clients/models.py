from django.db import models
from django_tenants.models import DomainMixin, TenantMixin


class Client(TenantMixin):
    name = models.CharField(max_length=255)

    class Meta:
        verbose_name = 'Client'
        verbose_name_plural = 'Clients'


class Domain(DomainMixin):
    pass
