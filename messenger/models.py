from cloudinary.models import CloudinaryField
from django.db import models


class Message(models.Model):
    title = models.CharField(
        max_length=255,
        null=False,
        blank=False
    )
    body = models.TextField(
        null=False,
        blank=False
    )
    image = CloudinaryField(
        "message_image",
        public_id='dynamicpublicid',
        folder="messages/images/",
        use_filename=True,
        unique_filename=False,
        null=True,
        blank=True
    )
