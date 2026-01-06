from django.conf import settings
from django.db import models


class StudentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    # You can extend this later with:
    # - skills
    # - interests
    # - learning_preferences
    # - career_goals

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "student_profile"

    def __str__(self) -> str:
        return f"StudentProfile({self.user.username})"
