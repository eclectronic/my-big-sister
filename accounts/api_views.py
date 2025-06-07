
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from datetime import date
from .models import Task
from .serializers import TaskSerializer

def reset_recurring_tasks(user):
    """Reset recurring tasks for a specific user"""
    today = date.today()
    tasks = Task.objects.filter(user=user, is_recurring=True, last_reset__lt=today)
    for task in tasks:
        task.completed = False
        task.last_reset = today
        task.save()

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Reset recurring tasks before returning queryset
        reset_recurring_tasks(self.request.user)
        return Task.objects.filter(user=self.request.user)

    @action(detail=True, methods=['post'])
    def toggle(self, request, pk=None):
        """Toggle task completion status"""
        task = self.get_object()
        task.completed = not task.completed
        task.save()
        serializer = self.get_serializer(task)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def toggle_recurring(self, request, pk=None):
        """Toggle task recurring status"""
        task = self.get_object()
        task.is_recurring = not task.is_recurring
        task.save()
        serializer = self.get_serializer(task)
        return Response(serializer.data)
