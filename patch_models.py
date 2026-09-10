with open("users/models.py", "r") as f:
    content = f.read()

new_model = """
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
"""

if "class UserTour" not in content:
    with open("users/models.py", "a") as f:
        f.write("\n" + new_model)
