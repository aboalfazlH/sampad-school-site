from django.urls import path
from . import views


app_name = 'news'

urlpatterns = [
    path("list/",views.AnnouncementsListView.as_view(),name="list"),
    path("announcement/<int:pk>",views.AnnouncementsDetailView.as_view(),name="detail"),
]