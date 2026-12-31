from django.contrib import admin
from .models import GalleryItem,SchoolAchievements,Ticket


admin.site.register(GalleryItem)
admin.site.register(SchoolAchievements)

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("full_name","phone_number","message_type","message")
    list_filter = ("message_type",) 