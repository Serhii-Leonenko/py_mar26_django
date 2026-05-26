from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail

from messenger.models import Message


@receiver(post_save, sender=Message)
def send_email_on_message_create(sender, instance, created, **kwargs):
    if created:
        send_mail(
            "You have created a new message",
            f"Title: {instance.title}, Body: {instance.body}",
            None,
            ["wotej15318@nuitx.com"], # !!! HARDCODED FOR EDUCATIONAL PURPOSES
            fail_silently=False,
        )
