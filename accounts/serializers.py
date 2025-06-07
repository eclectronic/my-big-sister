
from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'title', 'completed', 'is_recurring', 'created_at', 'last_reset']
        read_only_fields = ['id', 'created_at']
