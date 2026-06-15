from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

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

            return redirect(
                "accounts:edit_profile",
            )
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

    return render(
        request,
        "accounts/profile_detail.html",
        {
            "profile_user": profile_user,
            "profile": profile_user.profile,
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
        form = ProfileForm(
            instance=profile,
        )

    return render(
        request,
        "accounts/edit_profile.html",
        {"form": form},
    )