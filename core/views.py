from django.views import generic


class MainPageView(generic.TemplateView):
    template_name = 'core/home.html'

class AboutPageView(generic.TemplateView):
    template_name = 'core/about.html'