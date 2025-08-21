from django.contrib import admin
from django.urls import path, include
from accounts import views
from accounts.views import landing, home, add_task, toggle_task, delete_task, toggle_recurring, update_task, profile, add_event, delete_event, update_event, update_event_datetime, update_task_order

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('api/', include('accounts.api_urls')),
    path('', landing, name='landing'),
    path('home/', home, name='home'),
    path('add-task/', add_task, name='add_task'),
    path('toggle-task/<int:task_id>/', toggle_task, name='toggle_task'),
    path('delete-task/<int:task_id>/', delete_task, name='delete_task'),
    path('toggle-recurring/<int:task_id>/', toggle_recurring, name='toggle_recurring'),
    path('update-task/<int:task_id>/', update_task, name='update_task'),
    path('update-task-order/', update_task_order, name='update_task_order'),
    path('profile/', profile, name='profile'),

    path('add-event/', add_event, name='add_event'),
    path('delete-event/<int:event_id>/', delete_event, name='delete_event'),
    path('delete-events/', views.delete_events, name='delete_events'),
    path('update-event/<int:event_id>/', update_event, name='update_event'),
    path('update-event-datetime/<int:event_id>/', views.update_event_datetime, name='update_event_datetime'),
    path('get-event/<int:event_id>/', views.get_event, name='get_event'),
    path('get-event/<int:event_id>/', views.get_event, name='get_event'),
    path('update-task-order/', views.update_task_order, name='update_task_order'),
]