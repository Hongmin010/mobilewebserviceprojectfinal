from django.urls import path
from . import views

app_name = "pages"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("posts/", views.posts_list, name="posts"),
    path("seats/", views.seats_list, name="seats"),
    path("upload/", views.upload_post, name="upload"),
]
