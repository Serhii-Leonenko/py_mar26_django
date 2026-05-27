from cloudinary.forms import CloudinaryFileField
from django import forms

from messenger.models import Message


class MessageForm(forms.ModelForm):
    image = CloudinaryFileField()

    class Meta:
        model = Message
        fields = ['title', 'body', 'image']
        labels = {
            'body': 'Text',
        }
