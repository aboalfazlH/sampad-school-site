from django.contrib.auth.views import (
    LoginView,
    PasswordChangeView,
    LogoutView,
)
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import UpdateView, TemplateView

from .forms import (
    NationalCodeLoginForm,
    ProfileUpdateForm,
)


class UserLoginView(LoginView):
    template_name = "users/login.html"
    authentication_form = NationalCodeLoginForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("post_login")


class PostLoginView(LoginRequiredMixin, TemplateView):
    template_name = "users/post_login.html"

    def dispatch(self, request, *args, **kwargs):
        if request.user.must_change_password:
            return redirect("change_password")

        if not request.user.profile_completed:
            return redirect("edit_profile")

        return redirect(request.user.get_user_dashboard())


class UserPasswordChangeView(
    LoginRequiredMixin,
    PasswordChangeView
):
    template_name = "users/change_password.html"
    success_url = reverse_lazy("edit_profile")

    def form_valid(self, form):
        self.request.user.must_change_password = False
        self.request.user.save(
            update_fields=["must_change_password"]
        )

        return super().form_valid(form)


class ProfileUpdateView(
    LoginRequiredMixin,
    UpdateView
):
    form_class = ProfileUpdateForm
    template_name = "users/edit_profile.html"
    success_url = reverse_lazy("post_login")

    def get_object(self, queryset=None):
        return self.request.user

    def dispatch(self, request, *args, **kwargs):
        if request.user.must_change_password:
            return redirect("change_password")

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.profile_completed = True
        return super().form_valid(form)


class UserLogoutView(LoginRequiredMixin, LogoutView):
    next_page = reverse_lazy("login")

class BaseDashboardView(LoginRequiredMixin, TemplateView):
    dashboard_role = None
    dashboard_title = ""

    def dispatch(self, request, *args, **kwargs):
        if request.user.must_change_password:
            return redirect("change_password")

        if not request.user.profile_completed:
            return redirect("edit_profile")

        if not hasattr(request.user, self.dashboard_role):
            return redirect("post_login")

        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["dashboard_title"] = self.dashboard_title
        return context


class StudentDashboardView(BaseDashboardView):
    template_name = "users/dashboard.html"
    dashboard_role = "student"
    dashboard_title = "پنل دانش‌آموز"


class TeacherDashboardView(BaseDashboardView):
    template_name = "users/dashboard.html"
    dashboard_role = "teacher"
    dashboard_title = "پنل معلم"


class ParentDashboardView(BaseDashboardView):
    template_name = "users/dashboard.html"
    dashboard_role = "parent"
    dashboard_title = "پنل والدین"


class ManagerDashboardView(BaseDashboardView):
    template_name = "users/dashboard.html"
    dashboard_role = "manager"
    dashboard_title = "پنل مدیر"


class DeputyDashboardView(BaseDashboardView):
    template_name = "users/dashboard.html"
    dashboard_role = "deputy"
    dashboard_title = "پنل معاون"


class ConsultantDashboardView(BaseDashboardView):
    template_name = "users/dashboard.html"
    dashboard_role = "consultant"
    dashboard_title = "پنل مشاور"


class HomeView(TemplateView):
    template_name = "users/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["dashboard_title"] = "صفحه اصلی"
        return context
