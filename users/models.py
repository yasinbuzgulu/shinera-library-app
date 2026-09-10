from django.db import models
from django.conf import settings

# from django.contrib.auth.models import AbstractUser
# class CustomUser(AbstractUser):
#     # Add any extra fields here for the user
#     pass


class ThemePreference(models.Model):
	class ThemeMode(models.TextChoices):
		SYSTEM = 'system', 'System'
		LIGHT = 'light', 'Light'
		DARK = 'dark', 'Dark'

	user = models.OneToOneField(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		related_name='theme_preference',
	)
	theme_mode = models.CharField(
		max_length=10,
		choices=ThemeMode.choices,
		default=ThemeMode.SYSTEM,
	)
	accent_color = models.CharField(max_length=7, default='#4f46e5')
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return f'Theme preference for {self.user.username}'


class UserTour(models.Model):
    STATUS_CHOICES = (
        ('completed', 'Completed'),
        ('dismissed', 'Dismissed'),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='tours')
    tour_key = models.CharField(max_length=50)
    version = models.IntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'tour_key'], name='unique_user_tour')
        ]

    def __str__(self):
        return f"{self.user.username} - {self.tour_key} ({self.status})"
