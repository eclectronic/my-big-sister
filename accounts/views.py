from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.forms import UserCreationForm
from .models import Task, Event, Shortcut
import json
from datetime import date, time
from django.utils import timezone
from .models import Task, Event, Shortcut
from django.urls import path
from django.contrib import messages


def reset_recurring_tasks():
    today = date.today()
    tasks = Task.objects.filter(is_recurring=True, last_reset__lt=today)
    for task in tasks:
        task.completed = False
        task.last_reset = today
        task.save()

from django.contrib.auth import login, authenticate

def landing(request):
    if request.user.is_authenticated:
        # Show home page with available content for authenticated users
        from admin_panel.models import HomePageSection, WidgetCustomization
        
        # Get admin-managed content that users can add to their dashboard
        available_sections = HomePageSection.objects.filter(is_active=True)
        widget_customizations = {
            wc.widget_name: wc for wc in WidgetCustomization.objects.filter(is_enabled=True)
        }
        
        return render(request, 'accounts/authenticated_home.html', {
            'available_sections': available_sections,
            'widget_customizations': widget_customizations
        })

    error_message = None
    if request.method == 'POST':
        username = request.POST.get('login')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')  # Redirect to authenticated home page
        error_message = "Invalid username or password. Please try again."

    return render(request, 'accounts/landing.html', {'error_message': error_message})

@login_required
def home(request):
    from admin_panel.models import HomePageSection, WidgetCustomization
    
    reset_recurring_tasks()
    tasks = Task.objects.filter(user=request.user)
    events = Event.objects.filter(user=request.user)
    shortcuts = Shortcut.objects.filter(user=request.user).order_by('order')
    
    # Get admin-managed content
    admin_sections = HomePageSection.objects.filter(is_active=True)
    widget_customizations = {
        wc.widget_name: wc for wc in WidgetCustomization.objects.filter(is_enabled=True)
    }


    # Group events by timeframe
    today = date.today()
    tomorrow = today + timezone.timedelta(days=1)
    week_away = today + timezone.timedelta(days=7)

    event_groups = {
        'today': [],
        'soon': [],
        'later': [],
        'past': []
    }

    # Add relative time display for events and categorize them
    for event in events:
        event_date = event.event_date
        # Format as "Mon 6/6" - day abbreviation and M/D format
        day_abbr = event_date.strftime("%a")  # Mon, Tue, etc.
        month_day = event_date.strftime("%-m/%-d")  # 6/6 format

        if event.event_time:
            # Format time as 5:10pm
            time_str = event.event_time.strftime("%-I:%M%p").lower()
            event.relative_date = f"{day_abbr} {month_day} {time_str}"
        else:
            # Show only date when no time is specified
            event.relative_date = f"{day_abbr} {month_day}"

        # Categorize events
        if event_date < today:
            event_groups['past'].append(event)
        elif event_date == today:
            event_groups['today'].append(event)
        elif tomorrow <= event_date <= week_away:
            event_groups['soon'].append(event)
        else:
            event_groups['later'].append(event)

    # Sort past events in reverse chronological order (most recent first)
    event_groups['past'].sort(key=lambda e: (e.event_date, e.event_time or time.min), reverse=True)

    return render(request, 'accounts/home.html', {
        'tasks': tasks, 
        'event_groups': event_groups, 
        'shortcuts': shortcuts,
        'admin_sections': admin_sections,
        'widget_customizations': widget_customizations
    })

@login_required
def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        is_recurring = request.POST.get('is_recurring') == 'true'
        task = Task.objects.create(
            user=request.user,
            title=title,
            is_recurring=is_recurring
        )
        return JsonResponse({
            'id': task.id,
            'title': task.title,
            'is_recurring': task.is_recurring
        })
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

@login_required
def toggle_recurring(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.is_recurring = not task.is_recurring
    task.save()
    return JsonResponse({'is_recurring': task.is_recurring})

@login_required
def update_task(request, task_id):
    if request.method == 'POST':
        task = get_object_or_404(Task, id=task_id, user=request.user)
        task.title = request.POST.get('title')
        task.save()
        return JsonResponse({'status': 'success'})
    return JsonResponse({'error': 'Invalid request'}, status=400)
@login_required
def profile(request):
    if request.method == 'POST':
        user = request.user
        email = request.POST.get('email')
        username = request.POST.get('username')

        if email:
            user.email = email
        if username:
            user.username = username

        user.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('dashboard')

    return render(request, 'accounts/profile.html')



@login_required
def add_event(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        event_date = request.POST.get('event_date')
        event_time = request.POST.get('event_time')

        # Convert empty string to None
        if event_time == '':
            event_time = None

        event = Event.objects.create(
            user=request.user,
            title=title,
            event_date=event_date,
            event_time=event_time
        )
        return JsonResponse({
            'id': event.id,
            'title': event.title,
            'event_date': str(event.event_date),
            'event_time': str(event.event_time) if event.event_time else None
        })
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def delete_event(request, event_id):
    try:
        event = Event.objects.get(id=event_id, user=request.user)
        event.delete()
        return JsonResponse({'status': 'success'})
    except Event.DoesNotExist:
        return JsonResponse({'error': 'Event not found'}, status=404)

@login_required
def delete_events(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            event_ids = data.get('event_ids', [])

            # Delete events that belong to the current user
            Event.objects.filter(id__in=event_ids, user=request.user).delete()

            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def update_event(request, event_id):
    if request.method == 'POST':
        event = get_object_or_404(Event, id=event_id, user=request.user)
        event.title = request.POST.get('title')
        event.save()
        return JsonResponse({'status': 'success'})
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def update_event_datetime(request, event_id):
    if request.method == 'POST':
        event = get_object_or_404(Event, id=event_id, user=request.user)

        event_date = request.POST.get('event_date')
        event_time = request.POST.get('event_time')

        if event_date:
            event.event_date = event_date

        # Handle event_time - convert empty string or 'null' to None
        if 'event_time' in request.POST:
            if event_time == '' or event_time is None or event_time == 'null':
                event.event_time = None
            else:
                event.event_time = event_time

        event.save()

        # Return the updated event data for verification
        return JsonResponse({
            'status': 'success',
            'event_date': str(event.event_date),
            'event_time': str(event.event_time) if event.event_time else None
        })
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def get_event(request, event_id):
    try:
        event = Event.objects.get(id=event_id, user=request.user)
        return JsonResponse({
            'id': event.id,
            'title': event.title,
            'event_date': str(event.event_date),
            'event_time': str(event.event_time) if event.event_time else None
        })
    except Event.DoesNotExist:
        return JsonResponse({'error': 'Event not found'}, status=404)

@login_required
def update_task_order(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            task_ids = data.get('task_ids', [])

            # Update the order for each task
            for index, task_id in enumerate(task_ids):
                Task.objects.filter(id=task_id, user=request.user).update(order=index)

            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Invalid request'}, status=400)


@login_required
def add_shortcut(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        url = request.POST.get('url')
        shortcut = Shortcut.objects.create(
            user=request.user,
            title=title,
            url=url
        )
        return JsonResponse({
            'id': shortcut.id,
            'title': shortcut.title,
            'url': shortcut.url
        })
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def delete_shortcut(request, shortcut_id):
    try:
        shortcut = Shortcut.objects.get(id=shortcut_id, user=request.user)
        shortcut.delete()
        return JsonResponse({'status': 'success'})
    except Shortcut.DoesNotExist:
        return JsonResponse({'error': 'Shortcut not found'}, status=404)

@login_required
def update_shortcut(request, shortcut_id):
    if request.method == 'POST':
        shortcut = get_object_or_404(Shortcut, id=shortcut_id, user=request.user)
        shortcut.title = request.POST.get('title')
        shortcut.url = request.POST.get('url')
        shortcut.save()
        return JsonResponse({'status': 'success'})
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def update_shortcut_order(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            shortcut_ids = data.get('shortcut_ids', [])

            # Update the order for each shortcut
            for index, shortcut_id in enumerate(shortcut_ids):
                Shortcut.objects.filter(id=shortcut_id, user=request.user).update(order=index)

            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def video_player(request, video_id):
    """Video player page for YouTube videos"""
    title = request.GET.get('title', 'Video')
    return render(request, 'accounts/video_player.html', {
        'video_id': video_id,
        'title': title
    })