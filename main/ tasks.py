from celery import shared_task
from .models import Notification
from django.contrib.auth import get_user_model

User = get_user_model()

@shared_task
def send_notification(user_id, message, notif_type="in-app"):
    user = User.objects.get(id=user_id)
    Notification.objects.create(user=user, message=message, type=notif_type)
    # Extend: send email, SMS, push etc.
    print(f"Notification sent to {user.username}: {message}")
