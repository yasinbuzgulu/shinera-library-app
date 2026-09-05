import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from django.db import connection

with connection.cursor() as cursor:
    cursor.execute("ALTER TABLE clients_client ALTER COLUMN created_on SET DEFAULT CURRENT_DATE;")
    cursor.execute("ALTER TABLE clients_client ALTER COLUMN created_on DROP NOT NULL;")
    print("Database updated!")
