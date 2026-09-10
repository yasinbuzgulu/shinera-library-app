from .models import ThemePreference, UserTour
import json


def theme_preferences(request):
    if not request.user.is_authenticated:
        return {
            'theme_mode': ThemePreference.ThemeMode.SYSTEM,
            'accent_color': '#4f46e5',
            'completed_tours': '[]',
        }

    preference = ThemePreference.objects.filter(user=request.user).first()
    return {
        'theme_mode': preference.theme_mode if preference else ThemePreference.ThemeMode.SYSTEM,
        'accent_color': preference.accent_color if preference else '#4f46e5',
        'completed_tours': json.dumps(list(UserTour.objects.filter(user=request.user).values_list('tour_key', flat=True))),
    }