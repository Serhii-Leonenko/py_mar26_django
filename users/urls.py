from django.urls import include, path

from users.views import UserRegisterView, UserActivateView

app_name = "users"

urlpatterns = [
    path("register/", UserRegisterView.as_view(), name="register"),
    path("activate/<str:uid>/<str:token>/", UserActivateView.as_view(), name="activate"),
    path("", include("django.contrib.auth.urls")),
]
