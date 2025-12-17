from django.urls import path
from api.views import RegisterView, LoginView, LogoutView

urlpatterns=[
    path("register/",RegisterView.as_view(),name="register"),
    path("login/",LoginView.as_view(),name="login"),
    path("logout/", LogoutView.as_view(), name="loginout")
]
{
    "username":"test",
    "first_name":"test",
    "last_name":"test",
    "phone_number":"+998990054675",
    "password":"admin12345"
}