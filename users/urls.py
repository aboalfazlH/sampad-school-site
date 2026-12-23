from django.urls import path
from . import views

app_name = "users"

urlpatterns = [
    path("",views.HomeView.as_view(),name="home",),
    path("login/",views.UserLoginView.as_view(),name="login",),
    path("login/school/",views.SchoolLoginView.as_view(),name="school_login",),
    path("login/public/",views.PublicLoginView.as_view(),name="public_login",),
    path("register/",views.UserRegistrationView.as_view(),name="register",),
    path("logout/",views.UserLogoutView.as_view(),name="logout",),
    path("post-login/",views.PostLoginView.as_view(),name="post_login",),
    path("change-password/",views.UserPasswordChangeView.as_view(),name="change_password",),
    path("edit-profile/",views.ProfileUpdateView.as_view(),name="edit_profile",),
    path("dashboard/student/",views.StudentDashboardView.as_view(),name="student_dashboard",),
    path("dashboard/teacher/",views.TeacherDashboardView.as_view(),name="teacher_dashboard",),
    path("dashboard/parents/",views.ParentDashboardView.as_view(),name="parents_dashboard",),
    path("dashboard/manager/",views.ManagerDashboardView.as_view(),name="manager_dashboard",),
    path("dashboard/deputy/",views.DeputyDashboardView.as_view(),name="deputy_dashboard",),
    path("dashboard/consultant/",views.ConsultantDashboardView.as_view(),name="consultant_dashboard",),
    path("dashboard/user/",views.PublicDashboardView.as_view(),name="user_dashboard",),
]
