import re

files = {
    'users/views.py': {
        '"Your password has been successfully reset via SMS."': '_("Your password has been successfully reset via SMS.")',
        '"Invalid OTP code. Please try again."': '_("Invalid OTP code. Please try again.")',
    },
    'users/templates/users/sms_reset_request.html': {
        'SMS Password Reset': '{% trans "SMS Password Reset" %}',
        'Enter your phone number to receive a 6-digit OTP code.': '{% trans "Enter your phone number to receive a 6-digit OTP code." %}',
        'Phone Number': '{% trans "Phone Number" %}',
        'Send OTP': '{% trans "Send OTP" %}',
        'Back to login': '{% trans "Back to login" %}',
    },
    'users/templates/users/sms_reset_verify.html': {
        'Verify OTP': '{% trans "Verify OTP" %}',
        'Check your phone (or the server console) for the 6-digit OTP code.': '{% trans "Check your phone (or the server console) for the 6-digit OTP code." %}',
        '6-Digit OTP': '{% trans "6-Digit OTP" %}',
        'New Password': '{% trans "New Password" %}',
        'Reset Password': '{% trans "Reset Password" %}',
    },
    'users/templates/registration/password_reset_form.html': {
        'Reset Password': '{% trans "Reset Password" %}',
        "Enter your email address and we'll send you an email with instructions to reset your password.": '{% trans "Enter your email address and we\'ll send you an email with instructions to reset your password." %}',
        'Email Address': '{% trans "Email Address" %}',
        'Send Email': '{% trans "Send Email" %}',
        'Back to login': '{% trans "Back to login" %}',
    },
    'users/templates/registration/password_reset_done.html': {
        'Email Sent': '{% trans "Email Sent" %}',
        "We've emailed you instructions for setting your password, if an account exists with the email you entered. You should receive them shortly.": '{% trans "We\'ve emailed you instructions for setting your password, if an account exists with the email you entered. You should receive them shortly." %}',
        'Back to login': '{% trans "Back to login" %}',
    }
}

for file_path, replacements in files.items():
    try:
        with open(file_path, "r") as f:
            content = f.read()
            
        if file_path == 'users/views.py' and "gettext_lazy" not in content:
            content = "from django.utils.translation import gettext_lazy as _\n" + content

        for old, new in replacements.items():
            content = content.replace(old, new)

        with open(file_path, "w") as f:
            f.write(content)
    except FileNotFoundError:
        pass

