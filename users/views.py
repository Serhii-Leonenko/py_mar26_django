from django.contrib import messages
from django.urls import reverse_lazy
from django.views import generic, View

from users.forms import RegisterForm
from users.services.user_service import UserService


class UserRegisterView(generic.FormView):
    form_class = RegisterForm
    template_name = "registration/register.html"
    success_url = reverse_lazy("users:login")
    user_service = UserService()

    def form_valid(self, form: RegisterForm):
        url = self.request.build_absolute_uri("")
        self.user_service.register_user(
            validated_data=form.cleaned_data,
            url=url,
        )

        messages.success(self.request, "Check your email to activate your account.")

        return super().form_valid(form)


class UserActivateView(View):
    def get(self, request, uid, token):
        # ToDo convert uid(base64) to int pk
        # ToDo check token
        # ToDo mark user as active
        print(uid, token)
        ...