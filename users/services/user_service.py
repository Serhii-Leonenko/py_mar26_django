from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils.http import urlsafe_base64_encode

from users.services.activation_token_service import activation_token_service
from users.services.email_service import UserEmailService
from users.services.errors import UserAlreadyExist

User = get_user_model()



class UserService:
    def __init__(self, email_service: UserEmailService | None = None):
        self._email_service = email_service or UserEmailService()

    @staticmethod
    def _encode_user_id(user_id: int) -> str:
        return urlsafe_base64_encode(str(user_id).encode())

    def register_user(
        self,
        validated_data: dict,
        url: str
    ) -> User:
        with transaction.atomic():
            if User.objects.filter(email=validated_data['email']).exists():
                raise UserAlreadyExist(
                    f"User with email {validated_data['email']} already exists."
                )

            user = User.objects.create_user(**validated_data, is_active=False)
            token = activation_token_service.make_token(user)
            uid = self._encode_user_id(user.id)

            activation_link = f"{url}/users/activate/{uid}/{token}/"
            self._email_service.send_activation_email(
                username=user.username,
                email=user.email,
                activation_link=activation_link
            )

        return user

    def activate_user(self):
        ...
