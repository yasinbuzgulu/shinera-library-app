# Tenant Management Guide

This guide explains how a system administrator can manage tenants (customers) in our `django-tenants` architecture. 

## 1. Public Schema Setup

Before any customer tenants can be created, the system requires a "public" schema to handle the central routing and shared data. If this is the first time running the application, you must create the public tenant and the main domain.

Open the Django shell:
```bash
python manage.py shell
```

Then execute the following Python code to create the public tenant:
```python
from library_saas.models import Client, Domain

# create your public tenant
tenant = Client(schema_name='public',
                name='Shinera Public Library',
                paid_until='2099-12-31',
                on_trial=False)
tenant.save()

# Add one or more domains for the tenant
domain = Domain()
domain.domain = 'shinera.duckdns.org' # don't add your port or www here! on a local server you'll want to use localhost here
domain.tenant = tenant
domain.is_primary = True
domain.save()
```

## 2. Creating a New Tenant

To create a new tenant (SaaS client) for a customer, you can also use the Django shell. 

Open the Django shell:
```bash
python manage.py shell
```

Execute the following Python code, replacing `customer1` and the domain with the customer's specific details:
```python
from library_saas.models import Client, Domain

# create your first real tenant
tenant = Client(schema_name='customer1',
                name='Customer 1 Library',
                paid_until='2027-12-31',
                on_trial=True)
tenant.save() # migrate_schemas automatically called, your tenant is ready!

# Add one or more domains for the tenant
domain = Domain()
domain.domain = 'customer1.shinera.duckdns.org' # don't add your port or www here!
domain.tenant = tenant
domain.is_primary = True
domain.save()
```

## 3. Creating a Tenant Admin

Each tenant acts as an isolated instance, meaning users and superusers are scoped to the specific schema they belong to. To create an admin (superuser) for a newly created tenant, you must use the `tenant_command` wrapper.

Run the following command in your terminal:
```bash
python manage.py tenant_command createsuperuser --schema=customer1
```
Follow the prompts to set the username, email, and password for the tenant administrator.

## 4. Accessing the Tenant

The `django-tenants` architecture relies on subdomain routing to determine which schema to query for the incoming request.

When a customer navigates to `http://customer1.shinera.duckdns.org`, the application automatically:
1. Inspects the incoming hostname (`customer1.shinera.duckdns.org`).
2. Looks up the hostname in the `Domain` table (which lives in the `public` schema).
3. Finds the corresponding tenant (`customer1`).
4. Sets the PostgreSQL `search_path` to the `customer1` schema.

The customer can then access their specific library data and use their tenant-specific admin credentials at `http://customer1.shinera.duckdns.org/admin/`.

