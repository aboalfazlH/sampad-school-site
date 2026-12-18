from django.urls import path

from . import views

urlpatterns = [
    path(
        "teacher/assignments/",
        views.TeacherAssignmentsView.as_view(),
        name="teacher_assignments",
    ),

    path(
        "teacher/assignments/<int:assignment_id>/grades/<int:term>/",
        views.TeacherGradeEntryView.as_view(),
        name="teacher_grade_entry",
    ),
]
