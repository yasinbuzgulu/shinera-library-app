from django.contrib import admin
from django.urls import path
from clients import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.public_home, name='public_home'),
    path('register/', views.register, name='register'),
]
