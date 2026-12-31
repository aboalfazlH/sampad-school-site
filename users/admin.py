from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import (
    User,
    Student,
    Teacher,
    Parent,
    Deputy,
    Manager,
    Consultant
)
from .forms import UserAdminCreationForm,UserAdminChangeForm
from django.contrib import messages
from django.contrib.admin.models import LogEntry


@admin.action(description="حذف تاریخچه فعالیت‌ها در ادمین")
def delete_admin_history(modeladmin, request, queryset):
    deleted_count, _ = LogEntry.objects.filter(
        user__in=queryset
    ).delete()

    modeladmin.message_user(
        request,
        f"تعداد {deleted_count} رکورد از تاریخچه فعالیت کاربران حذف شد.",
        messages.SUCCESS
    )

@admin.register(User)
class CUserAdmin(UserAdmin):
    form = UserAdminChangeForm
    add_form = UserAdminCreationForm

    list_display = ("national_code","username","__str__","email","phone_number","is_active","is_staff")
    list_filter = ("last_login","is_active","is_staff")
    list_per_page = 20
    
    date_hierarchy = ("date_joined")

    search_fields = ("national_code","first_name","last_name")

    add_fieldsets = (
        (
            None,
            {
                "classes":("wide",),
                "fields":("national_code","phone_number","email","username","first_name","last_name","password1","password2")
            }
        ),
    )
    fieldsets = (
        (
            None,
            {
                "classes":("wide",),
                "fields":("national_code","username","phone_number","email","password")
            }
        ),
        (
            "ویژگی های کاربری",
            {
                "classes":("wide",),
                "fields":("first_name","last_name","display_name","must_change_password","profile_completed")
            }
        ),
        (
            "تقویم و تاریخ",
            {
                "classes":("collapse",),
                "fields":("date_joined","last_login","birth_date")
            }
        ),
    )
    readonly_fields = ("date_joined","last_login")
    actions = [delete_admin_history]

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("__str__","grade_level",)
    list_per_page=20

admin.site.register(Teacher)
admin.site.register(Parent)
admin.site.register(Deputy)
admin.site.register(Manager)
admin.site.register(Consultant)