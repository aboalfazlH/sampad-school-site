from django.views import generic
from .models import GalleryItem


class MainPageView(generic.TemplateView):
    template_name = 'core/home.html'

class AboutPageView(generic.TemplateView):
    template_name = 'core/about.html'

class ContactPageView(generic.TemplateView):
    template_name = 'core/contact.html'


class GalleryView(generic.TemplateView):
    template_name = 'core/gallery.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        items = GalleryItem.objects.all().order_by('-date')

        context["items"] = items
        context["items_json"] = [
            {
                'id': item.id,
                'cat': item.category,
                'label': item.get_category_display(),
                'date': item.date.strftime('%Y/%m/%d'),
                'title': item.title,
                'desc': item.description,
                'icon': item.icon,
                'src': item.image.url if item.image else '',
            }
            for item in items
        ]
        return context