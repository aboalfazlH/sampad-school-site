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
            RegexValidator(
                regex=REGEXS["phone_number"],
                message="شماره تلفن معتبر نیست."
            )
        ],
        blank=True,
        null=True,
        unique=True,
    )

    national_code = models.CharField(
        max_length=10,
        verbose_name="کد ملی",
        validators=[
            RegexValidator(
                regex=REGEXS["national_code"],
                message="کد ملی باید ۱۰ رقم باشد."
            )
        ],
        blank=True,
        null=True,
        unique=True,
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

    must_change_password = models.BooleanField(
        default=False,
        verbose_name="نیاز به تغییر رمز عبور"
    )

    profile_completed = models.BooleanField(
        default=False,
        verbose_name="پروفایل تکمیل شده"
    )
    
    email = models.EmailField(
        verbose_name="ایمیل",
        blank=True,
        null=True,
        unique=True,
    )

    EMAIL_FIELD = "email"
    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["email","phone_number",]

    def save(self, *args, **kwargs):
        if not self.email:
            self.email = None
        else:
            self.email = self.email.strip().lower()

        super().save(*args, **kwargs)

    def __str__(self):
        return (
            self.get_full_name()
            or self.username
        )

    def get_user_dashboard(self):

        if hasattr(self, "manager"):
            return "manager_dashboard"

        if hasattr(self, "deputy"):
            return "deputy_dashboard"

        if hasattr(self, "teacher"):
            return "teacher_dashboard"

        if hasattr(self, "consultant"):
            return "consultant_dashboard"

        if hasattr(self, "parent"):
            return "parents_dashboard"

        if hasattr(self, "student"):
            return "student_dashboard"

        return "user_dashboard"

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

    @property
    def subject_names(self):
        return list(
            self.teaching_assignments
            .select_related('subject')
            .values_list('subject__name', flat=True)
            .distinct()
        )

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
