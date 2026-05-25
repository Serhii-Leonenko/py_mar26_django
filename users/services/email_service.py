from django.contrib.auth import get_user_model
from django.core.mail import EmailMessage
from django.template.loader import render_to_string

User = get_user_model()


class UserEmailService:
    def send_activation_email(
        self,
        username: str,
        email: str,
        activation_link: str,
    ):
        html_content = render_to_string(
            "registration/email/acc_active_email.html",
            context={
                "username": username,
                "activation_link": activation_link,
            }
        )
        email = EmailMessage(
            subject="Activate your account",
            body=html_content,
            to=[email],
        )
        email.content_subtype = 'html'
        email.send()
