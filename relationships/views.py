from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from core.models import Notification

from .models import Follow

User = get_user_model()


@login_required
@require_POST
def toggle_follow(request, username):
    target_user = get_object_or_404(
        User,
        username=username,
    )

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

    if target_user == request.user:
        messages.warning(
            request,
            "You cannot follow yourself.",
        )

        return redirect(redirect_to)

    follow, created = Follow.objects.get_or_create(
        follower=request.user,
        following=target_user,
    )

    if created:
        Notification.objects.create(
            recipient=target_user,
            actor=request.user,
            notification_type="follow",
            message=f"{request.user.username} started following you.",
        )

        messages.success(
            request,
            f"You are now following {target_user.username}.",
        )
    else:
        follow.delete()

        messages.info(
            request,
            f"You unfollowed {target_user.username}.",
        )

    return redirect(redirect_to)
