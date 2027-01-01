from django.views import generic
from .models import Announcements


class AnnouncementsListView(generic.ListView):
    model = Announcements
    context_object_name = "announcements"
    template_name = "news/list.html"

class AnnouncementsDetailView(generic.DetailView):
    model = Announcements
    context_object_name = "announcement"
    template_name = "news/detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["share_data"] = {
            "title":self.object.title,
            "text":self.object.description
        }

        return context