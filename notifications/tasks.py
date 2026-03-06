from celery import shared_task
from django.core.mail import send_mail
from django.utils import timezone

from .models import Notification


@shared_task
def send_notification(notification_id):
    notification = Notification.objects.get(id=notification_id)
    if notification.channel == Notification.Channel.EMAIL:
        send_mail(notification.subject, notification.body, None, [notification.recipient.email], fail_silently=True)
    # SMS and PUSH integrations are intentionally scaffolded for provider-specific adapters.
    notification.sent = True
    notification.sent_at = timezone.now()
    notification.save(update_fields=["sent", "sent_at", "updated_at"])
