with open('locale/tr/LC_MESSAGES/django.po', 'r') as f:
    content = f.read()

translations = {
    'SMS Password Reset': 'SMS ile Şifre Sıfırlama',
    'Enter your phone number to receive a 6-digit OTP code.': '6 haneli doğrulama kodunu almak için telefon numaranızı girin.',
    'Phone Number': 'Telefon Numarası',
    'Send OTP': 'Kod Gönder',
    'Back to login': 'Giriş ekranına dön',
    'Verify OTP': 'Kodu Doğrula',
    'Check your phone (or the server console) for the 6-digit OTP code.': '6 haneli doğrulama kodu için telefonunuzu (veya sunucu konsolunu) kontrol edin.',
    '6-Digit OTP': '6 Haneli Doğrulama Kodu',
    'New Password': 'Yeni Şifre',
    'Reset Password': 'Şifreyi Sıfırla',
    "Enter your email address and we'll send you an email with instructions to reset your password.": 'E-posta adresinizi girin, şifrenizi sıfırlamanız için size talimatları içeren bir e-posta göndereceğiz.',
    'Email Address': 'E-posta Adresi',
    'Send Email': 'E-posta Gönder',
    'Email Sent': 'E-posta Gönderildi',
    "We've emailed you instructions for setting your password, if an account exists with the email you entered. You should receive them shortly.": 'Girdiğiniz e-posta adresiyle eşleşen bir hesap varsa, şifrenizi belirlemeniz için size talimatları içeren bir e-posta gönderdik. Kısa süre içinde almalısınız.',
    'Your password has been successfully reset via SMS.': 'Şifreniz SMS ile başarıyla sıfırlandı.',
    'Invalid OTP code. Please try again.': 'Geçersiz doğrulama kodu. Lütfen tekrar deneyin.',
}

for en, tr in translations.items():
    content = content.replace(f'msgid "{en}"\nmsgstr ""', f'msgid "{en}"\nmsgstr "{tr}"')

with open('locale/tr/LC_MESSAGES/django.po', 'w') as f:
    f.write(content)
