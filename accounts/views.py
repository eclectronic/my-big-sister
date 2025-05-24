
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Task

@login_required
def home(request):
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'accounts/home.html', {'tasks': tasks})

@login_required
def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        task = Task.objects.create(user=request.user, title=title)
        return JsonResponse({'id': task.id, 'title': task.title})
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def toggle_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id, user=request.user)
        task.completed = not task.completed
        task.save()
        return JsonResponse({'status': 'success'})
    except Task.DoesNotExist:
        return JsonResponse({'error': 'Task not found'}, status=404)

@login_required
def delete_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id, user=request.user)
        task.delete()
        return JsonResponse({'status': 'success'})
    except Task.DoesNotExist:
        return JsonResponse({'error': 'Task not found'}, status=404)
