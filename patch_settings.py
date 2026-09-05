import re

with open('mysite/settings.py', 'r') as f:
    content = f.read()

# Add LocaleMiddleware
content = re.sub(r"('django\.contrib\.sessions\.middleware\.SessionMiddleware',)", r"\1\n    'django.middleware.locale.LocaleMiddleware',", content)

# Add LANGUAGES and LOCALE_PATHS
i18n_settings = """
LANGUAGE_CODE = 'en'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

LANGUAGES = (
    ('en', 'English'),
    ('tr', 'Türkçe'),
)

LOCALE_PATHS = [
    BASE_DIR / 'locale',
]
"""
content = re.sub(r"LANGUAGE_CODE.*USE_TZ = True", i18n_settings, content, flags=re.DOTALL)

with open('mysite/settings.py', 'w') as f:
    f.write(content)
