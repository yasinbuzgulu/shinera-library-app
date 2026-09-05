with open("mysite/settings.py", "r") as f:
    content = f.read()

content = content.replace(
    "'https://shinera-library-app.onrender.com',",
    "'https://shinera-library-app.onrender.com',\n    'https://*.onrender.com',"
)
content = content.replace(
    "'https://shinera.duckdns.org',",
    "'https://shinera.duckdns.org',\n    'https://*.duckdns.org',"
)

if "CSRF_COOKIE_DOMAIN = None" not in content:
    content += "\nCSRF_COOKIE_DOMAIN = None\n"

with open("mysite/settings.py", "w") as f:
    f.write(content)
