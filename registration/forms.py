from django import forms
from django.contrib.auth.forms import AuthenticationForm


class SignInForm(AuthenticationForm):
    username = forms.CharField(
        label="Username",
        widget=forms.TextInput(
            attrs={
                "class": "sign-in__field",
                "autocomplete": "username",
            }
        ),
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
            attrs={
                "class": "sign-in__field",
                "autocomplete": "password",
            }
        ),
    )
    error_messages = {
        "invalid_login": ("Please enter a correct username and password."),
        "inactive": "This account is disabled.",
    }
