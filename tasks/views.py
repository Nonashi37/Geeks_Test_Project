from rest_framework import viewsets
from .models import Task
from .serializers import TaskListSerializer, TaskDetailSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all().order_by('-created_at')

    # Динамически выбираем сериализатор в зависимости от действия
    def get_serializer_class(self):
        if self.action == 'list':
            return TaskListSerializer
        return TaskDetailSerializer