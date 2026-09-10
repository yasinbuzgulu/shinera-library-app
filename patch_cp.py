with open("users/context_processors.py", "r") as f:
    content = f.read()

new_content = content.replace(
    "from .models import ThemePreference",
    "from .models import ThemePreference, UserTour\nimport json"
).replace(
    "'accent_color': '#4f46e5',",
    "'accent_color': '#4f46e5',\n            'completed_tours': '[]',"
).replace(
    "'accent_color': preference.accent_color if preference else '#4f46e5',",
    "'accent_color': preference.accent_color if preference else '#4f46e5',\n        'completed_tours': json.dumps(list(UserTour.objects.filter(user=request.user).values_list('tour_key', flat=True))),"
)

with open("users/context_processors.py", "w") as f:
    f.write(new_content)
