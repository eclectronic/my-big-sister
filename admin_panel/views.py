
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import JsonResponse
from .models import HomePageSection, WidgetCustomization
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json

def is_staff_user(user):
    return user.is_staff

@login_required
@user_passes_test(is_staff_user)
def admin_dashboard(request):
    sections = HomePageSection.objects.filter(is_active=True)
    widget_customizations = WidgetCustomization.objects.all()
    
    return render(request, 'admin_panel/dashboard.html', {
        'sections': sections,
        'widget_customizations': widget_customizations
    })

@login_required
@user_passes_test(is_staff_user)
def add_section(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        section_type = request.POST.get('section_type')
        youtube_video_id = request.POST.get('youtube_video_id')
        order = request.POST.get('order', 0)
        
        HomePageSection.objects.create(
            title=title,
            content=content,
            section_type=section_type,
            youtube_video_id=youtube_video_id if section_type == 'youtube_video' else None,
            order=int(order),
            created_by=request.user
        )
        
        messages.success(request, 'Section added successfully!')
        return redirect('admin_panel:admin_dashboard')
    
    return render(request, 'admin_panel/add_section.html')

@login_required
@user_passes_test(is_staff_user)
def delete_section(request, section_id):
    section = get_object_or_404(HomePageSection, id=section_id)
    section.delete()
    messages.success(request, 'Section deleted successfully!')
    return redirect('admin_panel:admin_dashboard')

@login_required
@user_passes_test(is_staff_user)
@require_POST
def toggle_section(request, section_id):
    section = get_object_or_404(HomePageSection, id=section_id)
    section.is_active = not section.is_active
    section.save()
    return JsonResponse({'status': 'success', 'is_active': section.is_active})

@login_required
@user_passes_test(is_staff_user)
def fetch_youtube_info(request, video_id):
    """Fetch YouTube video information via API"""
    info = HomePageSection.fetch_youtube_video_info(video_id)
    
    if info:
        return JsonResponse({
            'success': True,
            'title': info['title'],
            'channel_name': info['channel_name'],
            'description': info['description']
        })
    else:
        return JsonResponse({
            'success': False,
            'error': 'Could not fetch video information. Please check the video ID and ensure you have a valid YouTube API key.'
        })

@login_required
@user_passes_test(is_staff_user)
def edit_section(request, section_id):
    section = get_object_or_404(HomePageSection, id=section_id)
    
    if request.method == 'POST':
        section.title = request.POST.get('title')
        section.content = request.POST.get('content')
        section.section_type = request.POST.get('section_type')
        section.youtube_video_id = request.POST.get('youtube_video_id') if section.section_type == 'youtube_video' else None
        section.order = int(request.POST.get('order', 0))
        section.save()
        
        messages.success(request, 'Section updated successfully!')
        return redirect('admin_panel:admin_dashboard')
    
    return render(request, 'admin_panel/edit_section.html', {'section': section})
