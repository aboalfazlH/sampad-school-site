from django.urls import path

from . import views

app_name = "education"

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
    path(
        "student/grades/",
        views.StudentGradesView.as_view(),
        name="student_grades",
    ),
]
