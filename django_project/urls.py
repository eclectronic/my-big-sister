from django.contrib import admin
from django.urls import path, include
from accounts import views as accounts_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('admin-panel/', include('admin_panel.urls')),
    path('accounts/', include('allauth.urls')),
    path('api/', include('accounts.api_urls')),
    path('', accounts_views.landing, name='home'),
    path('dashboard/', accounts_views.home, name='dashboard'),
    path('home/', accounts_views.home, name='home_alt'),
    path('add-task/', accounts_views.add_task, name='add_task'),
    path('toggle-task/<int:task_id>/', accounts_views.toggle_task, name='toggle_task'),
    path('delete-task/<int:task_id>/', accounts_views.delete_task, name='delete_task'),
    path('toggle-recurring/<int:task_id>/', accounts_views.toggle_recurring, name='toggle_recurring'),
    path('update-task/<int:task_id>/', accounts_views.update_task, name='update_task'),
    path('update-task-order/', accounts_views.update_task_order, name='update_task_order'),
    path('profile/', accounts_views.profile, name='profile'),

    path('add-event/', accounts_views.add_event, name='add_event'),
    path('delete-event/<int:event_id>/', accounts_views.delete_event, name='delete_event'),
    path('delete-events/', accounts_views.delete_events, name='delete_events'),
    path('update-event/<int:event_id>/', accounts_views.update_event, name='update_event'),
    path('update-event-datetime/<int:event_id>/', accounts_views.update_event_datetime, name='update_event_datetime'),
    path('get-event/<int:event_id>/', accounts_views.get_event, name='get_event'),
    path('get-event/<int:event_id>/', accounts_views.get_event, name='get_event'),
    path('update-task-order/', accounts_views.update_task_order, name='update_task_order'),
    path('add-shortcut/', accounts_views.add_shortcut, name='add_shortcut'),
    path('delete-shortcut/<int:shortcut_id>/', accounts_views.delete_shortcut, name='delete_shortcut'),
    path('update-shortcut/<int:shortcut_id>/', accounts_views.update_shortcut, name='update_shortcut'),
    path('update-shortcut-order/', accounts_views.update_shortcut_order, name='update_shortcut_order'),
    path('video-player/<str:video_id>/', accounts_views.video_player, name='video_player'),
]