
from django.views import generic
from django.shortcuts import redirect
from django.contrib import messages

from .models import GalleryItem
from .forms import TicketForm

from news.models import Announcements
from users.models import Teacher


class TicketHandlerMixin:

    def post(self, request, *args, **kwargs):
        
        form = TicketForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'پیام شما با موفقیت ارسال شد.'
            )

            return redirect(request.path)

        context = self.get_context_data()
        context['ticket_form'] = form

        return self.render_to_response(context)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        if 'ticket_form' not in context:
            context['ticket_form'] = TicketForm()

        return context


class MainPageView(TicketHandlerMixin, generic.TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['gallery_items'] = GalleryItem.objects.all()[:4]
        context['announcements'] = Announcements.objects.all()[:3]
        context['teachers'] = Teacher.objects.all()[:3]

        return context


class AboutPageView(generic.TemplateView):
    template_name = 'core/about.html'


class ContactPageView(TicketHandlerMixin, generic.TemplateView):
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
