from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.validators import UnicodeUsernameValidator
from django.core.validators import RegexValidator




REGEXS = {
    "phone_number": r"^(?:(?:\+?98)|0)?9\d{2}[-\s]?\d{3}[-\s]?\d{4}$",
    "national_code": r"^[0-9]{10}$",
}

class User(AbstractUser):

    phone_number = models.CharField(
        max_length=15,
        verbose_name="شماره تلفن",
        validators=[
            RegexValidator(REGEXS["phone_number"])
        ],
    )

    national_code = models.CharField(
        max_length=10,
        unique=True,
        verbose_name="کد ملی",
        validators=[
            RegexValidator(REGEXS["national_code"])
        ],
    )

    display_name = models.CharField(
        max_length=110,
        verbose_name="نام نمایشی",
        blank=True,
    )

    birth_date = models.DateField(
        verbose_name="تاریخ تولد",
        blank=True,
        null=True,
    )

    username = models.CharField(
        max_length=150,
        unique=True,
        validators=[UnicodeUsernameValidator()],
        verbose_name="نام کاربری",
        blank=True,
        null=True,
        error_messages={
            "unique": "یک کاربر با همین نام کاربری وجود دارد",
        },
    )
    must_change_password = models.BooleanField(
    default=True,
    verbose_name="نیاز به تغییر رمز عبور"
)

    profile_completed = models.BooleanField(
    default=False,
    verbose_name="تکمیل پروفایل"
    )

    EMAIL_FIELD = "email"
    USERNAME_FIELD = "national_code"
    REQUIRED_FIELDS = ["email", "phone_number","username"]

    def __str__(self):
        return (
            self.display_name
            or self.get_full_name()
            or self.username
            or self.national_code
        )

    def get_user_dashboard(user):
        if hasattr(user, "student"):
            return "student_dashboard"

        if hasattr(user, "teacher"):
            return "teacher_dashboard"

        if hasattr(user, "parent"):
            return "parents_dashboard"

        if hasattr(user, "manager"):
            return "manager_dashboard"

        if hasattr(user, "deputy"):
            return "deputy_dashboard"

        if hasattr(user, "consultant"):
            return "consultant_dashboard"

        return "home"

class Student(models.Model):

    STATUS_CHOICES = [
        ("active", "فعال"),
        ("graduated", "فارغ‌التحصیل"),
        ("left", "ترک تحصیل"),
    ]

    GRADE_CHOICES = [
        (7, "هفتم"),
        (8, "هشتم"),
        (9, "نهم"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="student",
        verbose_name="کاربر"
    )

    grade_level = models.PositiveSmallIntegerField(
        choices=GRADE_CHOICES,
        default=7,
        verbose_name="پایه فعلی"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="active",
        verbose_name="وضعیت تحصیلی"
    )

    class Meta:
        verbose_name = "دانش آموز"
        verbose_name_plural = "دانش آموزان"

    def __str__(self):
        return self.user.get_full_name()

class Teacher(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="teacher",
        verbose_name="کاربر مربوطه",
    )

    class Meta:
        verbose_name = "معلم"
        verbose_name_plural = "معلمان"

    def __str__(self):
        return str(self.user)

class Parent(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="parent",
        verbose_name="کاربر مربوطه",
    )

    class Meta:
        verbose_name = "ولی"
        verbose_name_plural = "اولیا"

    def __str__(self):
        return str(self.user)

class Deputy(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="deputy",
        verbose_name="کاربر مربوطه",
    )

    class Meta:
        verbose_name = "معاون"
        verbose_name_plural = "معاونان"

    def __str__(self):
        return str(self.user)

class Manager(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="manager",
        verbose_name="کاربر مربوطه",
    )

    class Meta:
        verbose_name = "مدیر"
        verbose_name_plural = "مدیران"

    def __str__(self):
        return str(self.user)

class Consultant(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="consultant",
        verbose_name="کاربر مربوطه",
    )

    class Meta:
        verbose_name = "مشاور"
        verbose_name_plural = "مشاوران"

    def __str__(self):
        return str(self.user)


class ParentStudent(models.Model):

    RELATIONSHIPS = [
        ("father", "پدر"),
        ("mother", "مادر"),
        ("other", "سایر"),
    ]

    parent = models.ForeignKey(
        Parent,
        on_delete=models.CASCADE,
        related_name="children",
        verbose_name="ولی",
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="parents",
        verbose_name="دانش‌آموز",
    )

    relationship = models.CharField(
        max_length=20,
        choices=RELATIONSHIPS,
        verbose_name="نسبت",
    )

    class Meta:
        verbose_name = "ارتباط ولی و دانش‌آموز"
        verbose_name_plural = "ارتباط اولیا و دانش‌آموزان"
        constraints = [
            models.UniqueConstraint(
                fields=["parent", "student"],
                name="unique_parent_student",
            )
        ]

    def __str__(self):
        return f"{self.parent} - {self.student}"
