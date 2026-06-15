from django.urls import path

from . import views

app_name = "relationships"

urlpatterns = [
    path(
        "profile/<str:username>/follow/",
        views.toggle_follow,
        name="toggle_follow",
    ),
]