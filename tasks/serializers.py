from rest_framework import serializers
from .models import Task, Category, Tag

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

# 1. Сериализатор для краткого списка задач
class TaskListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'title', 'is_completed', 'created_at']

# 2. Сериализатор для детального просмотра, создания и обновления
class TaskDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'

    # Переопределяем чтение, чтобы выдать полную инфу по Category и Tag
    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['category'] = CategorySerializer(instance.category).data if instance.category else None
        representation['tags'] = TagSerializer(instance.tags.all(), many=True).data
        return representation