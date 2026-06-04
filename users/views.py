from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.shortcuts import get_object_or_404, redirect, render

from team_finder.constants import (
    FILTER_INTERESTED_IN_MY_PROJECTS,
    FILTER_OWNERS_OF_FAVORITE_PROJECTS,
    FILTER_OWNERS_OF_PARTICIPATING_PROJECTS,
    FILTER_PARTICIPANTS_OF_MY_PROJECTS,
)
from team_finder.pagination import paginate_queryset
from users.forms import LoginForm, ProfileEditForm, RegistrationForm
from users.models import User

FILTER_HANDLERS = {
    FILTER_OWNERS_OF_FAVORITE_PROJECTS: lambda user: User.objects.filter(
        owned_projects__interested_users=user,
    ),
    FILTER_OWNERS_OF_PARTICIPATING_PROJECTS: lambda user: User.objects.filter(
        owned_projects__participants=user,
    ).exclude(pk=user.pk),
    FILTER_INTERESTED_IN_MY_PROJECTS: lambda user: User.objects.filter(
        favorites__owner=user,
    ),
    FILTER_PARTICIPANTS_OF_MY_PROJECTS: lambda user: User.objects.filter(
        participated_projects__owner=user,
    ).exclude(pk=user.pk),
}


def register_view(request):
    form = RegistrationForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("users:login")
    return render(request, "users/register.html", {"form": form})


def login_view(request):
    form = LoginForm(request.POST or None, request=request)
    if form.is_valid():
        login(request, form.user)
        return redirect("projects:list")
    return render(request, "users/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("projects:list")


def user_detail_view(request, user_id):
    profile_user = get_object_or_404(
        User.objects.prefetch_related("owned_projects"),
        pk=user_id,
    )
    return render(request, "users/user-details.html", {"user": profile_user})


@login_required
def edit_profile_view(request):
    form = ProfileEditForm(
        request.POST or None,
        request.FILES or None,
        instance=request.user,
    )
    if form.is_valid():
        form.save()
        return redirect("users:detail", user_id=request.user.pk)
    return render(
        request,
        "users/edit_profile.html",
        {"form": form, "user": request.user},
    )


@login_required
def change_password_view(request):
    form = PasswordChangeForm(request.user, request.POST or None)
    if form.is_valid():
        form.save()
        login(request, request.user)
        return redirect("users:detail", user_id=request.user.pk)
    return render(request, "users/change_password.html", {"form": form})


def participants_list_view(request):
    queryset = User.objects.all()
    active_filter = None
    filter_value = request.GET.get("filter")
    if filter_value and request.user.is_authenticated:
        handler = FILTER_HANDLERS.get(filter_value)
        if handler:
            queryset = handler(request.user).distinct()
            active_filter = filter_value
    page_obj, query_prefix = paginate_queryset(request, queryset)
    return render(
        request,
        "users/participants.html",
        {
            "participants": page_obj,
            "page_obj": page_obj,
            "active_filter": active_filter,
            "query_prefix": query_prefix,
        },
    )
