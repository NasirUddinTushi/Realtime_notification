from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Notification
from .services import push_notification

@receiver(post_save, sender=Notification)
def on_notification_created(sender, instance: Notification, created: bool, **kwargs):
    if not created:
        return
    push_notification(
        instance.user_id,
        event={
            "type": "notification",
            "data": {
                "id": instance.id,
                "title": instance.title,
                "body": instance.body,
                "created_at": instance.created_at.isoformat(),
            },
        },
    )
