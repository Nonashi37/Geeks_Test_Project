from django.contrib import admin
from .models import Task, Category, Tag

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'is_completed', 'category', 'created_at')
    list_filter = ('is_completed', 'category')
    search_fields = ('title', 'description')

admin.site.register(Category)
admin.site.register(Tag)