from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from core.models import Notification

from .forms import CommentForm, PostForm
from .models import Comment, Like, Post


def get_safe_redirect_url(request):
    redirect_to = request.POST.get(
        "next",
        request.META.get("HTTP_REFERER", "core:home"),
    )

    if not url_has_allowed_host_and_scheme(
        url=redirect_to,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        redirect_to = "core:home"

    return redirect_to


@login_required
def post_detail(request, post_id):
    post = get_object_or_404(
        Post.objects
        .filter(is_active=True)
        .select_related("author", "author__profile")
        .prefetch_related("comments", "likes"),
        id=post_id,
    )

    active_comments = (
        post.comments
        .filter(is_active=True)
        .select_related("author", "author__profile")
    )

    liked_by_user = Like.objects.filter(
        post=post,
        user=request.user,
    ).exists()

    return render(
        request,
        "posts/post_detail.html",
        {
            "post": post,
            "active_comments": active_comments,
            "comment_form": CommentForm(),
            "liked_by_user": liked_by_user,
            "likes_count": post.likes.count(),
        },
    )


@login_required
@require_POST
def create_post(request):
    form = PostForm(
        request.POST,
        request.FILES,
    )

    if form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()

        messages.success(request, "Your post was published.")
    else:
        messages.error(request, form.errors.as_text())

    return redirect("core:home")


@login_required
def edit_post(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id,
        author=request.user,
        is_active=True,
    )

    if request.method == "POST":
        form = PostForm(
            request.POST,
            request.FILES,
            instance=post,
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Your post was updated.")

            return redirect(
                "posts:post_detail",
                post_id=post.id,
            )
    else:
        form = PostForm(instance=post)

    return render(
        request,
        "posts/edit_post.html",
        {
            "form": form,
            "post": post,
        },
    )


@login_required
@require_POST
def delete_post(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id,
        author=request.user,
    )

    post.is_active = False
    post.save(update_fields=["is_active"])

    messages.success(request, "Your post was deleted.")

    return redirect("core:home")


@login_required
@require_POST
def toggle_like(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id,
        is_active=True,
    )

    like, created = Like.objects.get_or_create(
        post=post,
        user=request.user,
    )

    if created and post.author != request.user:
        Notification.objects.create(
            recipient=post.author,
            actor=request.user,
            notification_type="like",
            post=post,
            message=f"{request.user.username} liked your post.",
        )

    if not created:
        like.delete()

    return redirect(get_safe_redirect_url(request))


@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id,
        is_active=True,
    )

    form = CommentForm(request.POST)

    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()

        if post.author != request.user:
            Notification.objects.create(
                recipient=post.author,
                actor=request.user,
                notification_type="comment",
                post=post,
                message=f"{request.user.username} commented on your post.",
            )

    return redirect(get_safe_redirect_url(request))


@login_required
@require_POST
def delete_comment(request, comment_id):
    comment = get_object_or_404(
        Comment.objects.select_related("post", "author"),
        id=comment_id,
        is_active=True,
    )

    if request.user == comment.author or request.user == comment.post.author:
        comment.is_active = False
        comment.save(update_fields=["is_active"])

        messages.success(request, "Comment deleted.")
    else:
        messages.error(
            request,
            "You do not have permission to delete this comment.",
        )

    return redirect(get_safe_redirect_url(request))
