from django.shortcuts import render, redirect
from django.contrib import messages
from django_tenants.utils import schema_context
from .models import Client, Domain
from django.contrib.auth import get_user_model

def public_home(request):
    return render(request, 'clients/home.html')

def register(request):
    if request.method == 'POST':
        library_name = request.POST.get('library_name')
        subdomain = request.POST.get('subdomain').lower().strip()
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if Client.objects.filter(schema_name=subdomain).exists():
            messages.error(request, "This subdomain is already taken. Please choose another one.")
            return render(request, 'clients/register.html')
            
        try:
            # Create Tenant
            tenant = Client(schema_name=subdomain, name=library_name)
            tenant.save() # Auto-creates the schema
            
            # Create Domain
            domain = Domain(domain=f"{subdomain}.localhost", tenant=tenant, is_primary=True)
            domain.save()
            
            # Create Admin User in Tenant Schema
            with schema_context(subdomain):
                User = get_user_model()
                User.objects.create_superuser(username=username, email=email, password=password)
                
            return render(request, 'clients/register_success.html', {'domain': domain.domain})
            
        except Exception as e:
            messages.error(request, f"An error occurred: {str(e)}")
            return render(request, 'clients/register.html')
            
    return render(request, 'clients/register.html')
