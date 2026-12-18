from django.db import models
from django.db.models import Q
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator


GRADE_LEVELS = [
    (7, "هفتم"),
    (8, "هشتم"),
    (9, "نهم"),
]

class AcademicYear(models.Model):
    title = models.CharField(
        max_length=20,
        verbose_name="عنوان سال تحصیلی",
        unique=True,
    )

    start_date = models.DateField(
        verbose_name="تاریخ شروع",
    )

    end_date = models.DateField(
        verbose_name="تاریخ پایان",
    )

    is_active = models.BooleanField(
        default=False,
        verbose_name="سال تحصیلی فعال",
    )

    class Meta:
        verbose_name = "سال تحصیلی"
        verbose_name_plural = "سال‌های تحصیلی"
        constraints = [
            models.CheckConstraint(
                condition=Q(end_date__gte=models.F("start_date")),
                name="academic_year_valid_dates",
            ),
            models.UniqueConstraint(
                fields=["is_active"],
                condition=Q(is_active=True),
                name="only_one_active_academic_year",
            ),
        ]

    def __str__(self):
        return self.title

class Classroom(models.Model):
    name = models.CharField(
        max_length=50,
        verbose_name="نام کلاس",
    )

    grade_level = models.PositiveSmallIntegerField(
        choices=GRADE_LEVELS,
        verbose_name="پایه تحصیلی",
    )

    class Meta:
        verbose_name = "کلاس"
        verbose_name_plural = "کلاس‌ها"

    def __str__(self):
        return f"{self.name}"

class Enrollment(models.Model):

    student = models.ForeignKey(
        "users.Student",
        on_delete=models.PROTECT,
        related_name="enrollments",
        verbose_name="دانش‌آموز",
    )

    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.PROTECT,
        related_name="enrollments",
        verbose_name="کلاس",
    )

    academic_year = models.ForeignKey(
            "education.AcademicYear",
            on_delete=models.PROTECT,
            related_name="enrollments",
            verbose_name="سال تحصیلی",
        )
    
    class Meta:
        verbose_name = "ثبت‌نام دانش‌آموز"
        verbose_name_plural = "ثبت‌نام دانش‌آموزان"
        constraints = [
            models.UniqueConstraint(
                fields=["student", "classroom"],
                name="unique_student_classroom",
            ),
            models.UniqueConstraint(
                            fields=["student", "academic_year"],
                            name="unique_student_enrollment_per_year",
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.classroom}"

class Subject(models.Model):

    name = models.CharField(
        max_length=100,
        verbose_name="نام درس",
    )

    grade_level = models.PositiveSmallIntegerField(
        choices=GRADE_LEVELS,
        verbose_name="پایه تحصیلی",
    )

    class Meta:
        verbose_name = "درس"
        verbose_name_plural = "درس‌ها"
        constraints = [
            models.UniqueConstraint(
                fields=["name", "grade_level"],
                name="unique_subject_per_grade",
            )
        ]

    def __str__(self):
        return f"{self.name} - پایه {self.grade_level}"

class TeachingAssignment(models.Model):
    teacher = models.ForeignKey(
        "users.Teacher",
        on_delete=models.PROTECT,
        related_name="teaching_assignments",
        verbose_name="معلم",
    )

    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.PROTECT,
        related_name="teaching_assignments",
        verbose_name="کلاس",
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.PROTECT,
        related_name="teaching_assignments",
        verbose_name="درس",
    )
    academic_year = models.ForeignKey(
        "education.AcademicYear",
        on_delete=models.PROTECT,
        related_name="teaching_assignments",
        verbose_name="سال تحصیلی",  
    )

    class Meta:
        verbose_name = "درس مربوط به معلم"
        verbose_name_plural = "درس های مربوط به معلم"
        constraints = [
            models.UniqueConstraint(
                fields=["teacher", "classroom", "subject"],
                name="unique_teaching_assignment",
            ),
            models.UniqueConstraint(
                fields=["teacher", "classroom", "subject", "academic_year"],
                name="unique_teaching_assignment_per_year",
            )
        ]

    def __str__(self):
        return f"{self.teacher} - {self.subject} - {self.classroom}"

    def clean(self):
        super().clean()

        if self.classroom_id and self.subject_id:
            if self.classroom.grade_level != self.subject.grade_level:
                raise ValidationError(
                    "پایه درس با پایه کلاس مطابقت ندارد."
                )

class SubjectGrade(models.Model):

    TERMS = [
        (1, "ترم اول"),
        (2, "ترم دوم"),
    ]

    enrollment = models.ForeignKey(
        "education.Enrollment",
        on_delete=models.PROTECT,
        related_name="grades",
        verbose_name="ثبت‌نام"
    )

    subject = models.ForeignKey(
        "education.Subject",
        on_delete=models.PROTECT,
        related_name="grades",
        verbose_name="درس"
    )

    term = models.PositiveSmallIntegerField(
        choices=TERMS,
        verbose_name="ترم"
    )

    formative_score = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="نمره تکوینی",
        validators=[
            MinValueValidator(0),
            MaxValueValidator(20),
        ],
    )

    final_score = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="نمره پایانی",
        validators=[
            MinValueValidator(0),
            MaxValueValidator(20),
        ],
    )

    
    class Meta:
        verbose_name = "نمره ی درس"
        verbose_name_plural = "نمره ی درس ها"
        constraints = [
            models.UniqueConstraint(
                fields=["enrollment", "subject", "term"],
                name="unique_subject_grade_per_term"
            ),
        ]

    def __str__(self):
        return f"{self.enrollment.student} - {self.subject}"