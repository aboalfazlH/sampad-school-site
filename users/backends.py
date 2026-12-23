from django.contrib.auth import get_user_model
from django.contrib.auth.backends import BaseBackend
from django.db.models import Q

User = get_user_model()


def is_school_member(user):
    roles = (
        "student",
        "teacher",
        "parent",
        "deputy",
        "manager",
        "consultant",
    )
    return any(hasattr(user, role) for role in roles)


class SchoolAuthenticationBackend(BaseBackend):

    def authenticate(self, request, school_identifier=None, password=None, **kwargs):
        if not school_identifier or not password:
            return None

        user = User.objects.filter(
            Q(username=school_identifier) |
            Q(national_code=school_identifier)
        ).first()

        if (
            user
            and user.check_password(password)
            and user.is_active
            and is_school_member(user)
        ):
            return user

        return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None


class PublicAuthenticationBackend(BaseBackend):

    def authenticate(self, request, public_identifier=None, password=None, **kwargs):
        if not public_identifier or not password:
            return None

        user = User.objects.filter(
            Q(username=public_identifier) |
            Q(phone_number=public_identifier) |
            Q(email__iexact=public_identifier)
        ).first()

        if (
            user
            and user.check_password(password)
            and user.is_active
            and not is_school_member(user)
        ):
            return user

        return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
