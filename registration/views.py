from django.contrib.auth.views import LoginView
from django.shortcuts import render

from .forms import SignInForm

# Create your views here.


class SignInView(LoginView):
    template_name = "registration/sign_in.html"
    authentication_form = SignInForm
    redirect_authenticated_user = True
