from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from core.models import Shop

User = get_user_model()

@receiver(post_save, sender=User)
def create_shop(sender, instance, created, **kwargs):
    if created and instance.role == 'vendor':
        Shop.objects.create(owner=instance, name=f"{instance.username} Shop")