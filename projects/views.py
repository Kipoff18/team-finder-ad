from http import HTTPStatus

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from projects.forms import ProjectForm
from projects.models import Project
from team_finder.constants import PROJECT_STATUS_CLOSED, PROJECT_STATUS_OPEN
from team_finder.pagination import paginate_queryset

PROJECT_FORM_TEMPLATE = "projects/create-project.html"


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
    )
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
    is_favorited = favorites.filter(pk=project.pk).exists()
    if is_favorited:
        favorites.remove(project)
    else:
        favorites.add(project)
    return JsonResponse({"status": "ok", "favorited": not is_favorited})


@login_required
@require_POST
def complete_project_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    if project.owner_id != request.user.id or project.status != PROJECT_STATUS_OPEN:
        return JsonResponse(
            {
                "status": "error",
                "detail": "Завершить проект может только автор открытого проекта.",
            },
            status=HTTPStatus.FORBIDDEN,
        )
    project.status = PROJECT_STATUS_CLOSED
    project.save(update_fields=["status"])
    return JsonResponse({"status": "ok", "project_status": project.status})


@login_required
@require_POST
def toggle_participate_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    if project.owner_id == request.user.id:
        return JsonResponse(
            {
                "status": "error",
                "detail": "Автор проекта не может записаться в участники.",
            },
            status=HTTPStatus.FORBIDDEN,
        )
    participants = project.participants
    is_participant = participants.filter(pk=request.user.pk).exists()
    if is_participant:
        participants.remove(request.user)
    else:
        participants.add(request.user)
    return JsonResponse({"status": "ok", "participant": not is_participant})


@login_required
def create_project_view(request):
    form = ProjectForm(request.POST or None)
    if form.is_valid():
        project = form.save(commit=False)
        project.owner = request.user
        project.save()
        project.participants.add(request.user)
        return redirect("projects:detail", project_id=project.pk)
    return render(
        request,
        PROJECT_FORM_TEMPLATE,
        {"form": form, "is_edit": False},
    )


@login_required
def edit_project_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id, owner=request.user)
    form = ProjectForm(request.POST or None, instance=project)
    if form.is_valid():
        form.save()
        return redirect("projects:detail", project_id=project.pk)
    return render(
        request,
        PROJECT_FORM_TEMPLATE,
        {"form": form, "is_edit": True},
    )
