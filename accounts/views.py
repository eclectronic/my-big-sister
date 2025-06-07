from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt, ensure_csrf_cookie
from django.middleware.csrf import get_token
from .models import Task
import json
from datetime import date
from django.utils import timezone
from datetime import date
from .models import Task

def add_cors_headers(response):
    """Add CORS headers to response"""
    response['Access-Control-Allow-Origin'] = '*'
    response['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
    response['Access-Control-Allow-Headers'] = 'Content-Type, Authorization, X-CSRFToken'
    response['Access-Control-Allow-Credentials'] = 'true'
    return response

@ensure_csrf_cookie
def get_csrf_token(request):
    """Get CSRF token for Angular frontend"""
    return JsonResponse({'csrfToken': get_token(request)})

def reset_recurring_tasks():
    today = date.today()
    tasks = Task.objects.filter(is_recurring=True, last_reset__lt=today)
    for task in tasks:
        task.completed = False
        task.last_reset = today
        task.save()

@csrf_exempt
def landing(request):
    """API endpoint for authentication"""
    if request.method == 'POST':
        data = json.loads(request.body)
        username = data.get('login')
        password = data.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return JsonResponse({'status': 'success', 'redirect': '/home/'})
        return JsonResponse({'error': 'Invalid username or password'}, status=400)

    return JsonResponse({'message': 'Use POST to authenticate'}, status=405)

@login_required
@csrf_exempt
def home(request):
    """API endpoint to get user's tasks"""
    if request.method == 'OPTIONS':
        response = JsonResponse({})
        return add_cors_headers(response)

    reset_recurring_tasks()
    tasks = Task.objects.filter(user=request.user)
    tasks_data = [{
        'id': task.id,
        'title': task.title,
        'completed': task.completed,
        'is_recurring': task.is_recurring,
        'created_at': task.created_at.isoformat() if hasattr(task, 'created_at') else None
    } for task in tasks]
    response = JsonResponse({'tasks': tasks_data})
    return add_cors_headers(response)

@login_required
@csrf_exempt
def add_task(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        title = data.get('title')
        is_recurring = data.get('is_recurring', False)
        task = Task.objects.create(
            user=request.user,
            title=title,
            is_recurring=is_recurring
        )
        return JsonResponse({
            'id': task.id,
            'title': task.title,
            'completed': task.completed,
            'is_recurring': task.is_recurring
        })
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
@csrf_exempt
def toggle_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id, user=request.user)
        task.completed = not task.completed
        task.save()
        return JsonResponse({
            'id': task.id,
            'title': task.title,
            'completed': task.completed,
            'is_recurring': task.is_recurring
        })
    except Task.DoesNotExist:
        return JsonResponse({'error': 'Task not found'}, status=404)

@login_required
@csrf_exempt
def delete_task(request, task_id):
    if request.method == 'DELETE':
        try:
            task = Task.objects.get(id=task_id, user=request.user)
            task.delete()
            return JsonResponse({'status': 'success'})
        except Task.DoesNotExist:
            return JsonResponse({'error': 'Task not found'}, status=404)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@login_required
@csrf_exempt
def toggle_recurring(request, task_id):
    if request.method == 'POST':
        task = get_object_or_404(Task, id=task_id, user=request.user)
        task.is_recurring = not task.is_recurring
        task.save()
        return JsonResponse({
            'id': task.id,
            'title': task.title,
            'completed': task.completed,
            'is_recurring': task.is_recurring
        })
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@login_required
@csrf_exempt
def update_task(request, task_id):
    if request.method == 'PUT':
        data = json.loads(request.body)
        task = get_object_or_404(Task, id=task_id, user=request.user)
        task.title = data.get('title', task.title)
        task.save()
        return JsonResponse({
            'id': task.id,
            'title': task.title,
            'completed': task.completed,
            'is_recurring': task.is_recurring
        })
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
@csrf_exempt
def profile(request):
    if request.method == 'GET':
        return JsonResponse({
            'username': request.user.username,
            'email': request.user.email
        })
    elif request.method == 'PUT':
        data = json.loads(request.body)
        user = request.user
        email = data.get('email')
        username = data.get('username')

        if email:
            user.email = email
        if username:
            user.username = username

        user.save()
        return JsonResponse({'status': 'success', 'message': 'Profile updated successfully'})

    return JsonResponse({'error': 'Method not allowed'}, status=405)

@login_required
@csrf_exempt
def edit_tasks(request):
    """API endpoint to get tasks for editing"""
    tasks = Task.objects.filter(user=request.user)
    tasks_data = [{
        'id': task.id,
        'title': task.title,
        'completed': task.completed,
        'is_recurring': task.is_recurring
    } for task in tasks]
    return JsonResponse({'tasks': tasks_data})

@login_required
@csrf_exempt
def edit_events(request):
    """API endpoint for events (placeholder)"""
    return JsonResponse({'events': []})