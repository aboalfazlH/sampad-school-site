from django.urls import path
from . import views


app_name = 'core'

urlpatterns = [
    path('',views.MainPageView.as_view(),name='home'),
    path('about/',views.AboutPageView.as_view(),name='about'),
    path('contact/',views.ContactPageView.as_view(),name='contact'),
    path('core/gallery/',views.GalleryView.as_view(),name='gallery'),
]