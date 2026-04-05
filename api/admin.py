# api/admin.py
from django.contrib import admin
from .models import Project, Task

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'owner', 'created_at']
    list_display_links = ['id', 'name']
    list_filter = ['created_at']
    search_fields = ['name', 'description']
    raw_id_fields = ['owner', 'members']  # ManyToMany

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'status', 'priority', 'project', 'assignee', 'created_at']
    list_display_links = ['id', 'title']
    list_filter = ['status', 'priority', 'project', 'created_at']
    search_fields = ['title', 'description']
    raw_id_fields = ['project', 'assignee', 'created_by']
    date_hierarchy = 'created_at'  # удобная навигация по датам