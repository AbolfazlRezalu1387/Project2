from django.shortcuts import render, redirect, get_object_or_404
from core.models import Task
from core.forms import TaskForm, RegisterForm
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from core.serializers import TaskSerializer
from rest_framework import status
from rest_framework.pagination import PageNumberPagination

@api_view(["GET","PATCH","DELETE"])
@permission_classes([IsAuthenticated])
def task_detail_api(request, task_id):
    tasks = get_object_or_404(Task, id=task_id, user=request.user)
    if request.method == "GET":
        tasks_serializer = TaskSerializer(tasks)

        return Response(tasks_serializer.data)
    elif request.method == "PATCH":
        tasks_serializer = TaskSerializer(tasks, data=request.data, partial=True)
        if tasks_serializer.is_valid():
            tasks_serializer.save(user=request.user)

            return Response(tasks_serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(tasks_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        tasks.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def task_list_api(request):
    if request.method == "GET":
        tasks = Task.objects.filter(user=request.user)
        search = request.query_params.get("search")
        search_status = request.query_params.get("status")

        if search and search_status:
            tasks = tasks.filter(title__icontains=search, status=search_status)
        elif search:
            tasks = tasks.filter(title__icontains=search)
        elif search_status:
            tasks = tasks.filter(status=search_status)

        tasks = tasks.order_by("-created_at")
        paginator = PageNumberPagination()
        paginator.page_size = 3
        page = paginator.paginate_queryset(tasks, request)
        tasks_serializer = TaskSerializer(page, many=True)

        return paginator.get_paginated_response(tasks_serializer.data)
    else:
        tasks_serializer = TaskSerializer(data=request.data)
        if tasks_serializer.is_valid():
            tasks_serializer.save(user=request.user)

            return Response(tasks_serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(tasks_serializer.errors, status=status.HTTP_400_BAD_REQUEST)


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()
        
    return render(request, "core/register.html", {
        "form": form
    })

@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == "POST":
        task.delete()
        return redirect("home")

    return render(request, "core/delete_task.html", {
        "task": task
    })

@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = TaskForm(instance=task)

    return render(request, "core/edit_task.html", {
        "form": form,
        "task": task
    })

@login_required
def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()

            return redirect("home")            
        
    else: 
        form = TaskForm()

    return render(request, "core/create_task.html", {"form": form})

@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user).order_by("-created_at")

    return render(request, "core/tasks.html", {"tasks": tasks})

def home(request):
    if request.user.is_authenticated:
        tasks = Task.objects.filter(user=request.user).order_by("-created_at")
        total_tasks = tasks.count()
        pending = tasks.filter(status="pending").count()
        completed = tasks.filter(status="completed").count()

        return render(request, "core/home.html", {"tasks": tasks[:5], "total_tasks": total_tasks, "pending": pending, "completed": completed})
    else:
        return render(request, "core/home.html", {"tasks": [], "total_tasks": 0, "pending": 0, "completed": 0})