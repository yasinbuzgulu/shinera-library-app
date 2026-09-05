import re

with open('mysite/urls.py', 'r') as f:
    content = f.read()

# Add i18n url
if 'i18n' not in content:
    content = re.sub(r"path\('admin/', admin\.site\.urls\),", r"path('admin/', admin.site.urls),\n    path('i18n/', include('django.conf.urls.i18n')),", content)

with open('mysite/urls.py', 'w') as f:
    f.write(content)
