import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from library.models import Book, BookImage

User.objects.filter(username="testuser").delete()
user = User.objects.create_superuser("testuser", "test@test.com", "password")

Book.objects.all().delete()
book = Book.objects.create(title="Test", author="Test")
# Simulate an image that was already uploaded
bi = BookImage(book=book, position=0)
bi.image.name = "v12345/test.jpg"
bi.save()

client = Client()
client.login(username="testuser", password="password")
response = client.get("/")
print("Response status:", response.status_code)
