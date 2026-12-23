
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import (
    UserChangeForm,
    UserCreationForm,
    PasswordChangeForm,
)
from django.core.exceptions import ValidationError

User = get_user_model()

def normalize_phone(value):
    value = value.strip().replace(" ", "").replace("-", "")

    if value.startswith("+98"):
        value = "0" + value[3:]
    elif value.startswith("98"):
        value = "0" + value[2:]

    if len(value) == 10 and value.startswith("9"):
        value = "0" + value

    if (
        len(value) != 11
        or not value.startswith("09")
        or not value.isdigit()
    ):
        raise ValidationError("شماره موبایل معتبر نیست.")

    return value

class SchoolLoginForm(forms.Form):
    identifier = forms.CharField(
        label="نام کاربری یا کد ملی",
        widget=forms.TextInput(attrs={
            "placeholder": "نام کاربری یا کد ملی خود را وارد کنید",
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

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        self.user_cache = None
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()

        identifier = cleaned_data.get("identifier")
        password = cleaned_data.get("password")

        if identifier and password:
            from django.contrib.auth import authenticate

            self.user_cache = authenticate(
                self.request,
                school_identifier=identifier.strip(),
                password=password,
            )

            if self.user_cache is None:
                raise forms.ValidationError(
                    "نام کاربری، کد ملی یا رمز عبور اشتباه است."
                )

        return cleaned_data

    def get_user(self):
        return self.user_cache

class PublicLoginForm(forms.Form):
    identifier = forms.CharField(
        label="نام کاربری، شماره موبایل یا ایمیل",
        widget=forms.TextInput(attrs={
            "placeholder": "نام کاربری، موبایل یا ایمیل",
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

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        self.user_cache = None
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()

        identifier = cleaned_data.get("identifier")
        password = cleaned_data.get("password")

        if identifier and password:
            from django.contrib.auth import authenticate

            identifier = identifier.strip()

            phone_candidate = (
                identifier.startswith("09")
                or identifier.startswith("9")
                or identifier.startswith("+98")
                or identifier.startswith("98")
            )

            if phone_candidate:
                try:
                    identifier = normalize_phone(identifier)
                except ValidationError:
                    pass

            self.user_cache = authenticate(
                self.request,
                public_identifier=identifier,
                password=password,
            )

            if self.user_cache is None:
                raise forms.ValidationError(
                    "نام کاربری، شماره موبایل، ایمیل یا رمز عبور اشتباه است."
                )

        return cleaned_data

    def get_user(self):
        return self.user_cache

class UserRegistrationForm(forms.ModelForm):
    full_name = forms.CharField(
        label="نام و نام خانوادگی",
        max_length=150,
        required=True,
    )

    password1 = forms.CharField(
        label="رمز عبور",
        min_length=8,
        widget=forms.PasswordInput,
    )

    password2 = forms.CharField(
        label="تکرار رمز عبور",
        widget=forms.PasswordInput,
    )

    class Meta:
        model = User
        fields = ("phone_number", "email")

        labels = {
            "phone_number": "شماره موبایل",
            "email": "ایمیل",
        }

        widgets = {
            "phone_number": forms.TextInput(attrs={
                "placeholder": "09123456789",
                "autocomplete": "tel",
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "example@email.com",
                "autocomplete": "email",
            }),
        }

    def clean_full_name(self):
        full_name = self.cleaned_data["full_name"].strip()
        parts = full_name.split()

        if len(parts) < 2:
            raise ValidationError(
                "لطفاً نام و نام خانوادگی خود را وارد کنید."
            )

        return full_name

    def clean_phone_number(self):
        phone = normalize_phone(
            self.cleaned_data["phone_number"]
        )

        if User.objects.filter(phone_number=phone).exists():
            raise ValidationError(
                "این شماره موبایل قبلاً ثبت شده است."
            )

        if User.objects.filter(username=phone).exists():
            raise ValidationError(
                "امکان ساخت حساب با این شماره وجود ندارد."
            )

        return phone

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if not email:
            return None

        email = email.strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError(
                "این ایمیل قبلاً ثبت شده است."
            )

        return email

    def clean(self):
        cleaned_data = super().clean()

        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            self.add_error(
                "password2",
                "رمزهای عبور یکسان نیستند.",
            )

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)

        parts = self.cleaned_data["full_name"].strip().split()

        user.first_name = parts[0]
        user.last_name = " ".join(parts[1:])

        user.username = self.cleaned_data["phone_number"]
        user.phone_number = self.cleaned_data["phone_number"]

        user.email = self.cleaned_data.get("email") or None

        user.set_password(self.cleaned_data["password1"])

        user.must_change_password = False
        user.profile_completed = True

        if commit:
            user.save()

        return user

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

    def clean_national_code(self):
        national_code = self.cleaned_data.get("national_code")

        if not national_code:
            raise ValidationError(
                "کد ملی برای حساب اعضای مدرسه الزامی است."
            )

        return national_code

    def clean_phone_number(self):
        phone = self.cleaned_data.get("phone_number")

        if not phone:
            return None

        phone = normalize_phone(phone)

        if User.objects.filter(phone_number=phone).exists():
            raise ValidationError(
                "این شماره موبایل قبلاً ثبت شده است."
            )

        return phone

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if not email:
            return None

        email = email.strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError(
                "این ایمیل قبلاً ثبت شده است."
            )

        return email

class ProfileUpdateForm(forms.ModelForm):

    class Meta:
        model = User
        fields = (
            "first_name",
            "last_name",
            "username",
            "display_name",
            "phone_number",
            "email",
            "birth_date",
        )

        labels = {
            "first_name": "نام",
            "last_name": "نام خانوادگی",
            "username": "نام کاربری",
            "display_name": "نام نمایشی",
            "phone_number": "شماره موبایل",
            "email": "ایمیل",
            "birth_date": "تاریخ تولد",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["first_name"].required = True
        self.fields["last_name"].required = True
        self.fields["username"].required = True
        self.fields["phone_number"].required = False
        self.fields["email"].required = False

    def clean_phone_number(self):
        phone = self.cleaned_data.get("phone_number")

        if not phone:
            return None

        phone = normalize_phone(phone)

        if User.objects.filter(
            phone_number=phone
        ).exclude(pk=self.instance.pk).exists():
            raise ValidationError(
                "این شماره موبایل قبلاً ثبت شده است."
            )

        return phone

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if not email:
            return None

        email = email.strip().lower()

        if User.objects.filter(
            email__iexact=email
        ).exclude(pk=self.instance.pk).exists():
            raise ValidationError(
                "این ایمیل قبلاً ثبت شده است."
            )

        return email

class UserPasswordChangeForm(PasswordChangeForm):
    pass