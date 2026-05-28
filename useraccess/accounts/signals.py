from django.db.models.signals import post_save
from django.contrib.auth.models import User, Group, Permission
from django.dispatch import receiver
from .models import Profile

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        group = Group.objects.get(name='Customer')  # Default group
        Profile.objects.create(user=instance, group=group)
        instance.groups.add(group)

        # Assign permissions dynamically
        permissions = Permission.objects.filter(codename__in=['view_user'])
        instance.user_permissions.set(permissions)