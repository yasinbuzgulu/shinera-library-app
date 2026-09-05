with open('locale/tr/LC_MESSAGES/django.po', 'r') as f:
    content = f.read()

missing = {
    'Active': 'Aktif',
    'Returned': 'İade Edildi',
    'New': 'Yeni',
    'Good': 'İyi',
    'Fair': 'Orta',
    'Poor': 'Kötü',
}

for en, tr in missing.items():
    if f'msgid "{en}"' not in content:
        content += f'\nmsgid "{en}"\nmsgstr "{tr}"\n'

with open('locale/tr/LC_MESSAGES/django.po', 'w') as f:
    f.write(content)
