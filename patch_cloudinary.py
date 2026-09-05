with open("mysite/settings.py", "r") as f:
    content = f.read()

# We need to add them to SHARED_APPS
if "'cloudinary_storage'" not in content:
    content = content.replace(
        "'django.contrib.staticfiles',",
        "'cloudinary_storage',\n    'django.contrib.staticfiles',\n    'cloudinary',"
    )

with open("mysite/settings.py", "w") as f:
    f.write(content)
