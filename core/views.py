from django.contrib.auth.decorators import login_required
from django.db.models import Count, Prefetch
from django.shortcuts import redirect, render

from posts.forms import CommentForm, PostForm
from posts.models import Comment, Like, Post
from relationships.models import Follow

from .models import Notification


@login_required
def home(request):
    feed_type = request.GET.get("feed", "all")

    following_ids = set(
        Follow.objects
        .filter(follower=request.user)
        .values_list("following_id", flat=True)
    )

    timeline_user_ids = list(following_ids)
    timeline_user_ids.append(request.user.id)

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

    if feed_type == "following":
        posts = posts.filter(author_id__in=timeline_user_ids)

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
            "feed_type": feed_type,
            "following_count": len(following_ids),
        },
    )


@login_required
def notifications(request):
    user_notifications = (
        Notification.objects
        .filter(recipient=request.user)
        .select_related("actor", "actor__profile", "post")
    )

    unread_count = user_notifications.filter(is_read=False).count()

    return render(
        request,
        "core/notifications.html",
        {
            "notifications": user_notifications,
            "unread_count": unread_count,
        },
    )


@login_required
def mark_notifications_read(request):
    Notification.objects.filter(
        recipient=request.user,
        is_read=False,
    ).update(is_read=True)

    return redirect("core:notifications")
