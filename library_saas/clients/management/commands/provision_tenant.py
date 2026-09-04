from django.core.management.base import BaseCommand
from clients.models import Client, Domain
from django.contrib.auth import get_user_model
from django_tenants.utils import schema_context

class Command(BaseCommand):
    help = 'Provisions a new tenant, its domain, and a superuser for that specific tenant.'

    def add_arguments(self, parser):
        parser.add_argument('--schema_name', required=True, help='Schema name for the tenant (e.g., public, tenant1)')
        parser.add_argument('--name', required=True, help='Name of the tenant')
        parser.add_argument('--domain', required=True, help='Domain name (e.g., mytenant.localhost)')
        parser.add_argument('--superuser_username', required=True, help='Superuser username')
        parser.add_argument('--superuser_email', required=True, help='Superuser email')
        parser.add_argument('--superuser_password', required=True, help='Superuser password')
        parser.add_argument('--is_primary', action='store_true', help='Is primary domain')

    def handle(self, *args, **options):
        schema_name = options['schema_name']
        name = options['name']
        domain_name = options['domain']
        superuser_username = options['superuser_username']
        superuser_email = options['superuser_email']
        superuser_password = options['superuser_password']
        is_primary = options['is_primary']

        # Create Tenant
        tenant, created = Client.objects.get_or_create(
            schema_name=schema_name,
            defaults={'name': name}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Successfully created tenant "{name}" with schema "{schema_name}"'))
        else:
            self.stdout.write(self.style.WARNING(f'Tenant with schema "{schema_name}" already exists'))

        # Create Domain
        domain, domain_created = Domain.objects.get_or_create(
            domain=domain_name,
            tenant=tenant,
            defaults={'is_primary': is_primary}
        )
        if domain_created:
            self.stdout.write(self.style.SUCCESS(f'Successfully created domain "{domain_name}" for tenant "{name}"'))
        else:
            self.stdout.write(self.style.WARNING(f'Domain "{domain_name}" already exists for tenant "{name}"'))

        # Create Superuser in tenant schema
        with schema_context(schema_name):
            User = get_user_model()
            if not User.objects.filter(username=superuser_username).exists():
                User.objects.create_superuser(
                    username=superuser_username,
                    email=superuser_email,
                    password=superuser_password
                )
                self.stdout.write(self.style.SUCCESS(f'Successfully created superuser "{superuser_username}" for tenant "{name}"'))
            else:
                self.stdout.write(self.style.WARNING(f'Superuser "{superuser_username}" already exists in tenant "{name}"'))

