from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import StudentProfile


@receiver(post_save, sender=User)
def create_student_profile(sender, instance: User, created: bool, **kwargs):
    if created:
        if not (instance.is_staff or instance.is_superuser):
            StudentProfile.objects.get_or_create(user=instance)
