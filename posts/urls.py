from django.urls import path

from . import views

app_name = "posts"

urlpatterns = [
    path(
        "posts/create/",
        views.create_post,
        name="create_post",
    ),

    path(
        "posts/<uuid:post_id>/",
        views.post_detail,
        name="post_detail",
    ),

    path(
        "posts/<uuid:post_id>/edit/",
        views.edit_post,
        name="edit_post",
    ),

    path(
        "posts/<uuid:post_id>/delete/",
        views.delete_post,
        name="delete_post",
    ),

    path(
        "posts/<uuid:post_id>/like/",
        views.toggle_like,
        name="toggle_like",
    ),

    path(
        "posts/<uuid:post_id>/comment/",
        views.add_comment,
        name="add_comment",
    ),

    path(
        "comments/<uuid:comment_id>/delete/",
        views.delete_comment,
        name="delete_comment",
    ),
]
