
from django.urls import path

from configapp.views import *

urlpatterns = [
    path('signup',SignUpView.as_view()),
    path('login/',LogInView.as_view()),
    path('logout/',LogOutView.as_view()),
    path('Profile/',ProfileView.as_view()),
    path('Profileupdate/',ProfileUpdate.as_view()),
    path('Passwordupdate/',PasswordUpdateView.as_view()),
    path('forgot/',ForgotView.as_view()),
    path('reset/',ResetView.as_view()),



]