from urllib.parse import urljoin

from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode

from users.services.activation_token_service import activation_token_service
from users.services.email_service import UserEmailService
from users.services.errors import UserAlreadyExist, UserNotFound, UserAlreadyActive, UserActivationTokenIsInvalid

User = get_user_model()



class UserService:
    def __init__(self, email_service: UserEmailService | None = None):
        self._email_service = email_service or UserEmailService()

    @staticmethod
    def _encode_user_id(user_id: int) -> str:
        return urlsafe_base64_encode(str(user_id).encode())

    @staticmethod
    def _decode_user_id(encoded_user_id: str) -> int:
        return int(urlsafe_base64_decode(encoded_user_id).decode())

    @staticmethod
    def _get_activation_link(url: str, uid: str, token: str) -> str:
        return urljoin(url, f"/users/activate/{uid}/{token}/")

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

            activation_link = self._get_activation_link(url, uid, token)
            self._email_service.send_activation_email(
                username=user.username,
                email=user.email,
                activation_link=activation_link
            )

        return user

    def activate_user(
        self,
        uid: str,
        token: str,
    ) -> User:
        try:
            user_id = self._decode_user_id(uid)
            user = User.objects.get(id=user_id)
        except (User.DoesNotExist, ValueError):
            raise UserNotFound(f"User with id {uid} does not exist.")

        if user.is_active:
            raise UserAlreadyActive(f"User: {user.username} already is_active.")

        token_is_valid = activation_token_service.check_token(user, token)

        if not token_is_valid:
            raise UserActivationTokenIsInvalid(
                f"Token: {token} is not valid for user: {user.username}."
            )

        user.is_active = True
        user.save(update_fields=['is_active'])

        return user
