import logging
from urllib.request import Request

from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import generic, View

from users.forms import RegisterForm
from users.services.errors import UserNotFound, UserAlreadyActive, UserActivationTokenIsInvalid
from users.services.user_service import UserService


logger = logging.getLogger(__name__)


class UserRegisterView(generic.FormView):
    form_class = RegisterForm
    template_name = "registration/register.html"
    success_url = reverse_lazy("users:login")
    user_service = UserService()

    def form_valid(self, form: RegisterForm):
        url = self.request.build_absolute_uri("")

        validated_data = {
            "username": form.cleaned_data["username"],
            "email": form.cleaned_data["email"],
            "password": form.cleaned_data["password1"],
            "first_name": form.cleaned_data["first_name"],
            "last_name": form.cleaned_data["last_name"],
        }

        self.user_service.register_user(
            validated_data=validated_data,
            url=url,
        )

        messages.success(self.request, "Check your email to activate your account.")

        return super().form_valid(form)


class UserActivateView(View):
    user_service = UserService()

    def get(self, request: Request, uid: str, token: str) -> HttpResponse:
        try:
           self.user_service.activate_user(uid, token)
        except UserNotFound:
            messages.error(self.request, "User not found.")
        except UserAlreadyActive:
            messages.warning(self.request, "User is already activated.")
        except UserActivationTokenIsInvalid as error:
            logger.error(error)
            messages.error(self.request, "Activation token is invalid.")
        else:
            messages.success(self.request, "Activation success.")

        return redirect("users:login")
