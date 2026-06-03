from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from users.forms import (
    CustomPasswordChangeForm,
    LoginForm,
    ProfileEditForm,
    RegistrationForm,
)
from users.models import User
from users.pagination import paginate_queryset

FILTER_HANDLERS = {
    "owners-of-favorite-projects": lambda user: User.objects.filter(
        owned_projects__interested_users=user,
    ),
    "owners-of-participating-projects": lambda user: User.objects.filter(
        owned_projects__participants=user,
    ).exclude(pk=user.pk),
    "interested-in-my-projects": lambda user: User.objects.filter(
        favorites__owner=user,
    ),
    "participants-of-my-projects": lambda user: User.objects.filter(
        participated_projects__owner=user,
    ).exclude(pk=user.pk),
}


def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/users/login/")
        return render(request, "users/register.html", {"form": form})
    return render(request, "users/register.html", {"form": RegistrationForm()})


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST, request=request)
        if form.is_valid():
            login(request, form.user)
            return redirect("/projects/list")
        return render(request, "users/login.html", {"form": form})
    return render(request, "users/login.html", {"form": LoginForm(request=request)})


def logout_view(request):
    logout(request)
    return redirect("/projects/list")


def user_detail_view(request, user_id):
    profile_user = get_object_or_404(
        User.objects.prefetch_related("owned_projects"),
        pk=user_id,
    )
    return render(request, "users/user-details.html", {"user": profile_user})


@login_required
def edit_profile_view(request):
    if request.method == "POST":
        form = ProfileEditForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect(f"/users/{request.user.id}/")
        return render(
            request,
            "users/edit_profile.html",
            {"form": form, "user": request.user},
        )
    form = ProfileEditForm(instance=request.user)
    return render(
        request,
        "users/edit_profile.html",
        {"form": form, "user": request.user},
    )


@login_required
def change_password_view(request):
    if request.method == "POST":
        form = CustomPasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            form.save()
            login(request, request.user)
            return redirect(f"/users/{request.user.id}/")
        return render(request, "users/change_password.html", {"form": form})
    return render(
        request,
        "users/change_password.html",
        {"form": CustomPasswordChangeForm(request.user)},
    )


def participants_list_view(request):
    queryset = User.objects.all().order_by("-id")
    active_filter = None
    filter_value = request.GET.get("filter")
    if filter_value and request.user.is_authenticated:
        handler = FILTER_HANDLERS.get(filter_value)
        if handler:
            queryset = handler(request.user).distinct().order_by("-id")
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
