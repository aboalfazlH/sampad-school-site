from django.contrib import admin
from .models import News,Announcements


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("id","title","author")

@admin.register(Announcements)
class AnnouncementsAdmin(admin.ModelAdmin):
    list_display = ("id","title","author")