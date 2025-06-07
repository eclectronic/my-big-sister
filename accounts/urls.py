
from django.urls import path, include
from . import views

urlpatterns = [
    path('accounts/', include('allauth.urls')),
    path('', views.landing, name='landing'),
    path('home/', views.home, name='home'),
    path('add-task/', views.add_task, name='add_task'),
    path('toggle-task/<int:task_id>/', views.toggle_task, name='toggle_task'),
    path('delete-task/<int:task_id>/', views.delete_task, name='delete_task'),
    path('toggle-recurring/<int:task_id>/', views.toggle_recurring, name='toggle_recurring'),
    path('update-task/<int:task_id>/', views.update_task, name='update_task'),
    path('profile/', views.profile, name='profile'),
    path('edit-tasks/', views.edit_tasks, name='edit_tasks'),
    path('edit-events/', views.edit_events, name='edit_events'),
]
