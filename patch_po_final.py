with open('locale/tr/LC_MESSAGES/django.po', 'r') as f:
    content = f.read()

translations = {
    'Stop': 'Durdur',
    'Cancel': 'İptal',
    'Save Book': 'Kitabı Kaydet',
    'Reading': 'Okunan',
    'Search by title, author, or ISBN...': 'Başlık, yazar veya ISBN ile ara...',
    'Start typing to search your collection.': 'Koleksiyonunuzda aramak için yazmaya başlayın.',
    'Login': 'Giriş Yap',
    "Your username and password didn't match. Please try again.": 'Kullanıcı adı ve şifre eşleşmedi. Lütfen tekrar deneyin.',
    'Username': 'Kullanıcı Adı',
    'Password': 'Şifre',
    'Log In': 'Giriş Yap',
    'Forgot password?': 'Şifremi Unuttum?',
    'Search Library': 'Kütüphanede Ara',
    'Profile': 'Profil',
    'Library Stats': 'Kütüphane İstatistikleri',
    'Total Books': 'Toplam Kitap',
    'Add New Book': 'Yeni Kitap Ekle',
    'Scan Barcode': 'Barkod Tara',
    'Fetch Info': 'Bilgi Getir',
    'Book Details': 'Kitap Detayları',
}

for en, tr in translations.items():
    content = content.replace(f'msgid "{en}"\nmsgstr ""', f'msgid "{en}"\nmsgstr "{tr}"')

with open('locale/tr/LC_MESSAGES/django.po', 'w') as f:
    f.write(content)
