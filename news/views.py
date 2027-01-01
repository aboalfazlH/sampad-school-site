from django.views import generic
from .models import Announcements


class AnnouncementsListView(generic.ListView):
    model = Announcements
    context_object_name = "announcements"
    template_name = "news/list.html"