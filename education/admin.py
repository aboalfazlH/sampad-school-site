from django.contrib import admin
from .models import AcademicYear,Enrollment,SubjectGrade,Subject,Classroom,TeachingAssignment


admin.site.register(AcademicYear)
admin.site.register(SubjectGrade)
admin.site.register(Enrollment)
admin.site.register(Classroom)
admin.site.register(Subject)
admin.site.register(TeachingAssignment)