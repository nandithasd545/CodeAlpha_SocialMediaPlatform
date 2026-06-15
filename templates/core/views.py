from django.contrib.auth.decorators import login_required
from django.db.models import Count, Prefetch
from django.shortcuts import render

from posts.forms import CommentForm, PostForm
from posts.models import Comment, Like, Post


@login_required
def home(request):
    posts = (
        Post.objects
        .filter(is_active=True)
        .select_related("author", "author__profile")
        .prefetch_related(
            Prefetch(
                "comments",
                queryset=(
                    Comment.objects
                    .filter(is_active=True)
                    .select_related("author", "author__profile")
                ),
                to_attr="active_comments",
            )
        )
        .annotate(likes_count=Count("likes"))
    )

    liked_post_ids = set(
        Like.objects
        .filter(user=request.user)
        .values_list("post_id", flat=True)
    )

    return render(
        request,
        "core/home.html",
        {
            "posts": posts,
            "post_form": PostForm(),
            "comment_form": CommentForm(),
            "liked_post_ids": liked_post_ids,
        },
    )