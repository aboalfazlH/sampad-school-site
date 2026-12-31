from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.http import Http404
from django.shortcuts import redirect
from django.urls import reverse
from django.views.generic import ListView, TemplateView

from .models import (
    AcademicYear,
    Enrollment,
    TeachingAssignment,
    SubjectGrade,
)
from .forms import GradeEntryFormSet


class TeacherAssignmentsView(LoginRequiredMixin, ListView):
    template_name = "education/teacher_assignments.html"
    context_object_name = "assignments"

    def get_queryset(self):
        if not hasattr(self.request.user, "teacher"):
            raise PermissionDenied

        return TeachingAssignment.objects.filter(
            teacher=self.request.user.teacher,
            academic_year__is_active=True,
        ).select_related(
            "classroom",
            "subject",
            "academic_year",
        )

class TeacherGradeEntryView(LoginRequiredMixin, TemplateView):
    template_name = "education/teacher_grade_entry.html"

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        if not hasattr(request.user, "teacher"):
            raise PermissionDenied

        if request.user.must_change_password:
            return redirect("users:change_password")

        if not request.user.profile_completed:
            return redirect("users:edit_profile")

        return super().dispatch(request, *args, **kwargs)

    def get_assignment(self):
        try:
            return TeachingAssignment.objects.select_related(
                "teacher",
                "classroom",
                "subject",
                "academic_year",
            ).get(
                pk=self.kwargs["assignment_id"],
                teacher=self.request.user.teacher,
                academic_year__is_active=True,
            )
        except TeachingAssignment.DoesNotExist:
            raise Http404("درس مورد نظر شما پیدا نشد.")

    def get_enrollments(self):
        assignment = self.get_assignment()

        return Enrollment.objects.filter(
            classroom=assignment.classroom,
            academic_year=assignment.academic_year,
            student__status="active",
        ).select_related(
            "student__user",
            "classroom",
            "academic_year",
        ).order_by(
            "student__user__last_name",
            "student__user__first_name",
        )

    def get_initial_data(self):
        assignment = self.get_assignment()
        enrollments = self.get_enrollments()

        grades = {
            grade.enrollment_id: grade
            for grade in SubjectGrade.objects.filter(
                enrollment__in=enrollments,
                subject=assignment.subject,
                term=self.kwargs["term"],
            )
        }

        initial = []

        for enrollment in enrollments:
            grade = grades.get(enrollment.pk)

            initial.append({
                "enrollment": enrollment,
                "formative_score": (
                    grade.formative_score if grade else None
                ),
                "final_score": (
                    grade.final_score if grade else None
                ),
            })

        return initial

    def get_formset(self, data=None):
        enrollments = self.get_enrollments()

        return GradeEntryFormSet(
            data=data,
            initial=self.get_initial_data(),
            form_kwargs={
                "enrollment_queryset": enrollments,
            },
            prefix="grades",
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["assignment"] = self.get_assignment()
        context["term"] = int(self.kwargs["term"])
        if "formset" not in kwargs:
            context["formset"] = self.get_formset()

        return context

    def get(self, request, *args, **kwargs):
        self.get_assignment()
        self.get_enrollments()

        if int(self.kwargs["term"]) not in (1, 2):
            raise Http404

        return super().get(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        assignment = self.get_assignment()
        enrollments = self.get_enrollments()

        if int(self.kwargs["term"]) not in (1, 2):
            raise Http404

        formset = self.get_formset(request.POST)

        if formset.is_valid():
            submitted_ids = [
                form.cleaned_data["enrollment"].pk
                for form in formset.forms
            ]

            expected_ids = list(
                enrollments.values_list("pk", flat=True)
            )

            if (
                len(submitted_ids) != len(set(submitted_ids))
                or submitted_ids != expected_ids
            ):
                raise PermissionDenied

            with transaction.atomic():
                for form in formset.forms:
                    data = form.cleaned_data
                    enrollment = data["enrollment"]

                    SubjectGrade.objects.update_or_create(
                        enrollment=enrollment,
                        subject=assignment.subject,
                        term=int(self.kwargs["term"]),
                        defaults={
                            "formative_score": data["formative_score"],
                            "final_score": data["final_score"],
                        },
                    )

            return redirect(
                "education:teacher_grade_entry",
                assignment_id=assignment.pk,
                term=self.kwargs["term"],
            )

        return self.render_to_response(
            self.get_context_data(formset=formset)
        )

class StudentGradesView(LoginRequiredMixin, ListView):
    template_name = "education/student_grades.html"
    context_object_name = "grades"

    def get_queryset(self):
        if not hasattr(self.request.user, "student"):
            raise PermissionDenied

        return SubjectGrade.objects.filter(
            enrollment__student=self.request.user.student
        ).select_related(
            "subject",
            "enrollment",
            "enrollment__classroom",
            "enrollment__academic_year",
        ).order_by(
            "-enrollment__academic_year__start_date",
            "subject__name",
            "term",
        )