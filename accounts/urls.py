
from django.urls import path, include
from . import views

urlpatterns = [
    path('accounts/', include('allauth.urls')),
    path('api/csrf/', views.get_csrf_token, name='api_csrf'),
    path('api/auth/', views.landing, name='api_auth'),
    path('api/home/', views.home, name='api_home'),
    path('api/add-task/', views.add_task, name='api_add_task'),
    path('api/toggle-task/<int:task_id>/', views.toggle_task, name='api_toggle_task'),
    path('api/delete-task/<int:task_id>/', views.delete_task, name='api_delete_task'),
    path('api/toggle-recurring/<int:task_id>/', views.toggle_recurring, name='api_toggle_recurring'),
    path('api/update-task/<int:task_id>/', views.update_task, name='api_update_task'),
    path('api/profile/', views.profile, name='api_profile'),
    path('api/edit-tasks/', views.edit_tasks, name='api_edit_tasks'),
    path('api/edit-events/', views.edit_events, name='api_edit_events'),
]
