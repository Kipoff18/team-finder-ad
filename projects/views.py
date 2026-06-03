from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from projects.forms import ProjectForm
from projects.models import Project
from users.pagination import paginate_queryset


def project_list_view(request):
    queryset = Project.objects.select_related("owner").prefetch_related(
        "participants",
    )
    page_obj, query_prefix = paginate_queryset(request, queryset)
    return render(
        request,
        "projects/project_list.html",
        {
            "projects": page_obj.object_list,
            "page_obj": page_obj,
            "query_prefix": query_prefix,
        },
    )


@login_required
def favorite_projects_view(request):
    queryset = request.user.favorites.select_related("owner").prefetch_related(
        "participants",
    ).order_by("-created_at")
    page_obj, query_prefix = paginate_queryset(request, queryset)
    return render(
        request,
        "projects/favorite_projects.html",
        {
            "projects": page_obj.object_list,
            "page_obj": page_obj,
            "query_prefix": query_prefix,
        },
    )


def project_detail_view(request, project_id):
    project = get_object_or_404(
        Project.objects.select_related("owner").prefetch_related("participants"),
        pk=project_id,
    )
    return render(request, "projects/project-details.html", {"project": project})


@login_required
@require_POST
def toggle_favorite_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    favorites = request.user.favorites
    if favorites.filter(pk=project.pk).exists():
        favorites.remove(project)
        favorited = False
    else:
        favorites.add(project)
        favorited = True
    return JsonResponse({"status": "ok", "favorited": favorited})


@login_required
@require_POST
def complete_project_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    if project.owner_id != request.user.id or project.status != Project.STATUS_OPEN:
        return JsonResponse({"status": "error"}, status=403)
    project.status = Project.STATUS_CLOSED
    project.save(update_fields=["status"])
    return JsonResponse({"status": "ok", "project_status": "closed"})


@login_required
@require_POST
def toggle_participate_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    if project.owner_id == request.user.id:
        return JsonResponse({"status": "error"}, status=403)
    participants = project.participants
    if participants.filter(pk=request.user.pk).exists():
        participants.remove(request.user)
        return JsonResponse({"status": "ok", "participant": False})
    participants.add(request.user)
    return JsonResponse({"status": "ok", "participant": True})


@login_required
def create_project_view(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            project.participants.add(request.user)
            return redirect(f"/projects/{project.id}/")
        return render(
            request,
            "projects/create-project.html",
            {"form": form, "is_edit": False},
        )
    return render(
        request,
        "projects/create-project.html",
        {"form": ProjectForm(), "is_edit": False},
    )


@login_required
def edit_project_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id, owner=request.user)
    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect(f"/projects/{project.id}/")
        return render(
            request,
            "projects/create-project.html",
            {"form": form, "is_edit": True},
        )
    return render(
        request,
        "projects/create-project.html",
        {
            "form": ProjectForm(instance=project),
            "is_edit": True,
        },
    )
