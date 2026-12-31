from django.contrib.auth import login
from django.contrib.auth.views import (
    LoginView,
    PasswordChangeView,
    LogoutView,
)
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import (
    UpdateView,
    TemplateView,
    FormView,
)
from .forms import (
    SchoolLoginForm,
    PublicLoginForm,
    UserRegistrationForm,
    ProfileUpdateForm,
)
from education.models import (
    AcademicYear,
    Enrollment
)


class UserLoginView(TemplateView):
    template_name = "users/auth.html"


class SchoolLoginView(LoginView):
    template_name = "users/auth.html"
    authentication_form = SchoolLoginForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("users:post_login")


class PublicLoginView(LoginView):
    template_name = "users/auth.html"
    authentication_form = PublicLoginForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("users:post_login")


class UserRegistrationView(FormView):
    template_name = "users/auth.html"
    form_class = UserRegistrationForm
    success_url = reverse_lazy("users:post_login")

class PostLoginView(LoginRequiredMixin, TemplateView):
    template_name = "users/post_login.html"

    def dispatch(self, request, *args, **kwargs):
        user = request.user

        if user.must_change_password:
            return redirect("users:change_password")

        if not user.profile_completed:
            return redirect("users:edit_profile")

        return redirect(f"users:{user.get_user_dashboard()}")

class UserPasswordChangeView(LoginRequiredMixin,PasswordChangeView):
    template_name = "users/change_password.html"
    success_url = reverse_lazy("users:edit_profile")

    def form_valid(self, form):
        response = super().form_valid(form)

        self.request.user.must_change_password = False
        self.request.user.save(
            update_fields=["must_change_password"]
        )

        return response

class ProfileUpdateView(LoginRequiredMixin,UpdateView):
    form_class = ProfileUpdateForm
    template_name = "users/edit_profile.html"
    success_url = reverse_lazy("users:post_login")

    def get_object(self, queryset=None):
        return self.request.user

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            if request.user.must_change_password:
                return redirect("users:change_password")

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.profile_completed = True
        return super().form_valid(form)

class UserLogoutView(LoginRequiredMixin, LogoutView):
    next_page = reverse_lazy("users:login")

class BaseDashboardView(LoginRequiredMixin,TemplateView,):
    dashboard_role = None
    dashboard_title = ""

    def dispatch(self, request, *args, **kwargs):
        user = request.user

        if not user.is_authenticated:
            return self.handle_no_permission()

        if user.must_change_password:
            return redirect("users:change_password")

        if not user.profile_completed:
            return redirect("users:edit_profile")

        if not hasattr(user, self.dashboard_role):
            return redirect("users:post_login")

        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["dashboard_title"] = self.dashboard_title
        context["dashboard_role"] = self.dashboard_role

        return context

from education.models import Enrollment



class StudentDashboardView(BaseDashboardView):
    template_name = "users/dashboards/student.html"
    dashboard_role = "student"
    dashboard_title = "پنل دانش‌آموز"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user = self.request.user
        student = user.student

        enrollment = Enrollment.objects.filter(
            student=student,
            academic_year__is_active=True,
        ).select_related(
            "classroom",
            "academic_year",
        ).first()

        context["student"] = student
        context["enrollment"] = enrollment

        context["student_name"] = (
            user.__str__()
        )

        context["student_initial"] = (
            context["student_name"][0]
            if context["student_name"]
            else "؟"
        )

        context["student_dashboard_data"] = {
            "name": context["student_name"],
            "initial": context["student_initial"],
            "grade": student.get_grade_level_display(),
            "classroom": (
                enrollment.classroom.name
                if enrollment else ""
            ),
            "student_number": user.username,
        }

        return context

class TeacherDashboardView(BaseDashboardView):
    template_name = "users/dashboards/teacher.html"
    dashboard_role = "teacher"
    dashboard_title = "پنل معلم"

class ParentDashboardView(BaseDashboardView):
    template_name = "users/dashboards/parents.html"
    dashboard_role = "parent"
    dashboard_title = "پنل والدین"

class ManagerDashboardView(BaseDashboardView):
    template_name = "users/dashboards/manager.html"
    dashboard_role = "manager"
    dashboard_title = "پنل مدیر"

class DeputyDashboardView(BaseDashboardView):
    template_name = "users/dashboards/deputy.html"
    dashboard_role = "deputy"
    dashboard_title = "پنل معاون"


class ConsultantDashboardView(BaseDashboardView):
    template_name = "users/dashboards/consultant.html"
    dashboard_role = "consultant"
    dashboard_title = "پنل مشاور"


class PublicDashboardView(LoginRequiredMixin,TemplateView,):
    template_name = "users/public_dashboard.html"

    def dispatch(self, request, *args, **kwargs):
        user = request.user

        if user.must_change_password:
            return redirect("users:change_password")

        if not user.profile_completed:
            return redirect("users:edit_profile")

        if user.is_school_member:
            return redirect("users:post_login")

        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["dashboard_title"] = "پنل کاربر"
        return context


class HomeView(TemplateView):
    template_name = "users/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["dashboard_title"] = "صفحه اصلی"
        return context
