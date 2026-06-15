from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from posts.models import Post
from relationships.models import Follow

from .forms import ProfileForm, SignupForm
from .models import Profile, User


def signup(request):
    if request.user.is_authenticated:
        return redirect("core:home")

    if request.method == "POST":
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request,
                "Your account was created successfully.",
            )

            return redirect("accounts:edit_profile")
    else:
        form = SignupForm()

    return render(
        request,
        "accounts/signup.html",
        {"form": form},
    )


def profile_detail(request, username):
    profile_user = get_object_or_404(
        User.objects.select_related("profile"),
        username=username,
    )

    user_posts = (
        Post.objects
        .filter(
            author=profile_user,
            is_active=True,
        )
        .annotate(
            likes_count=Count("likes"),
        )
    )

    is_following = False

    if request.user.is_authenticated and request.user != profile_user:
        is_following = Follow.objects.filter(
            follower=request.user,
            following=profile_user,
        ).exists()

    followers_count = profile_user.follower_relationships.count()
    following_count = profile_user.following_relationships.count()

    return render(
        request,
        "accounts/profile_detail.html",
        {
            "profile_user": profile_user,
            "profile": profile_user.profile,
            "user_posts": user_posts,
            "is_following": is_following,
            "followers_count": followers_count,
            "following_count": following_count,
            "posts_count": user_posts.count(),
        },
    )


@login_required
def edit_profile(request):
    profile, _ = Profile.objects.get_or_create(
        user=request.user,
    )

    if request.method == "POST":
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile,
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your profile was updated successfully.",
            )

            return redirect(
                "accounts:profile_detail",
                username=request.user.username,
            )
    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        "accounts/edit_profile.html",
        {"form": form},
    )


@login_required
def discover_people(request):
    query = request.GET.get("q", "").strip()

    users = (
        User.objects
        .select_related("profile")
        .exclude(id=request.user.id)
        .order_by("username")
    )

    if query:
        users = users.filter(
            Q(username__icontains=query)
            | Q(profile__display_name__icontains=query)
            | Q(profile__bio__icontains=query)
            | Q(profile__location__icontains=query)
        )

    following_ids = set(
        Follow.objects
        .filter(follower=request.user)
        .values_list("following_id", flat=True)
    )

    return render(
        request,
        "accounts/discover_people.html",
        {
            "users": users,
            "query": query,
            "following_ids": following_ids,
        },
    )