from django import forms
from django.contrib.auth.forms import (
    UserChangeForm,
    UserCreationForm,
    AuthenticationForm,
    PasswordChangeForm,
)
from .models import User


class UserAdminChangeForm(UserChangeForm):
    class Meta:
        model = User
        fields = "__all__"

class UserAdminCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = (
            "national_code",
            "phone_number",
            "email",
            "username",
            "first_name",
            "last_name",
        )

class NationalCodeLoginForm(AuthenticationForm):
    username = forms.CharField(
        label="کد ملی",
        max_length=10,
        widget=forms.TextInput(attrs={
            "placeholder": "کد ملی خود را وارد کنید",
            "autocomplete": "username",
        }),
    )

    password = forms.CharField(
        label="رمز عبور",
        strip=False,
        widget=forms.PasswordInput(attrs={
            "placeholder": "رمز عبور خود را وارد کنید",
            "autocomplete": "current-password",
        }),
    )

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = (
            "first_name",
            "last_name",
            "display_name",
            "phone_number",
            "email",
            "birth_date",
        )
        labels = {
            "first_name": "نام",
            "last_name": "نام خانوادگی",
            "display_name": "نام نمایشی",
            "phone_number": "شماره تلفن",
            "email": "ایمیل",
            "birth_date": "تاریخ تولد",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["first_name"].required = True
        self.fields["last_name"].required = True
        self.fields["phone_number"].required = True

class UserPasswordChangeForm(PasswordChangeForm):
    pass
