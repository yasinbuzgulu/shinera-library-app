from django.contrib import admin
from django_tenants.admin import TenantAdminMixin
from .models import Client, Domain

class DomainInline(admin.TabularInline):
    model = Domain
    max_num = 1
    extra = 1

@admin.register(Client)
class ClientAdmin(TenantAdminMixin, admin.ModelAdmin):
    list_display = ('name', 'schema_name', 'created_on')
    search_fields = ('name', 'schema_name')
    inlines = [DomainInline]

