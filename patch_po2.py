import re

with open('locale/tr/LC_MESSAGES/django.po', 'r') as f:
    content = f.read()

translations = {
    'Title': 'Başlık',
    'Author': 'Yazar',
    'ISBN': 'ISBN',
    'Page count': 'Sayfa Sayısı',
    'Publisher': 'Yayınevi',
    'Status': 'Durum',
    'Condition': 'Kondisyon',
    'Genre': 'Tür',
}

for en, tr in translations.items():
    content = content.replace(f'msgid "{en}"\nmsgstr ""', f'msgid "{en}"\nmsgstr "{tr}"')

with open('locale/tr/LC_MESSAGES/django.po', 'w') as f:
    f.write(content)
