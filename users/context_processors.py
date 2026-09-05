from .models import ThemePreference


def theme_preferences(request):
    if not request.user.is_authenticated:
        return {
            'theme_mode': ThemePreference.ThemeMode.SYSTEM,
            'accent_color': '#4f46e5',
        }

    preference = ThemePreference.objects.filter(user=request.user).first()
    return {
        'theme_mode': preference.theme_mode if preference else ThemePreference.ThemeMode.SYSTEM,
        'accent_color': preference.accent_color if preference else '#4f46e5',
    }