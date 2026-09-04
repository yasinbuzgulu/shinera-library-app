from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    # Redirect public root straight to admin for B2B admin-managed workflow
    path('', RedirectView.as_view(url='/admin/', permanent=False), name='public_home'),
]
