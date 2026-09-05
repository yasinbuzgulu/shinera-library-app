import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from library.models import Book, BookImage
from django.core.files.uploadedfile import SimpleUploadedFile

User.objects.filter(username="testuser").delete()
user = User.objects.create_superuser("testuser", "test@test.com", "password")

book = Book.objects.create(title="Test", author="Test")
BookImage.objects.create(book=book, image=SimpleUploadedFile("test.jpg", b"123"), position=0)

client = Client()
client.login(username="testuser", password="password")
response = client.get("/")
print("Response status:", response.status_code)
