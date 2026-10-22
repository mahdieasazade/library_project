from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):
    password1 = forms.CharField(
        label="رمز عبور",
        widget=forms.PasswordInput,
        help_text="رمز عبور باید حداقل ۸ کاراکتر داشته باشد."
    )

    password2 = forms.CharField(
        label="تکرار رمز عبور",
        widget=forms.PasswordInput,
        help_text="رمز عبور را دوباره وارد کنید."
    )

    class Meta:
        model = User
        fields = ["username", "password1", "password2"]
        labels = {"username": "نام کاربری",}

    def clean_password1(self):
        password = self.cleaned_data.get("password1")

        if not password.isascii():
            raise forms.ValidationError(
            "رمز عبور باید فقط شامل حروف انگلیسی، اعداد و نمادهای انگلیسی باشد."
            )

        return password

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].help_text = (
            "از رمز عبور حداقل ۸ کاراکتری استفاده کنید."
        )