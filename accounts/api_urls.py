
from django.urls import path
from . import api_views

urlpatterns = [
    path('tasks/', api_views.TaskListCreateView.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', api_views.TaskDetailView.as_view(), name='task-detail'),
    path('tasks/<int:task_id>/toggle/', api_views.toggle_task, name='toggle-task'),
]
