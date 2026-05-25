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
