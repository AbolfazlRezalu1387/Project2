from django.contrib import admin
from core.models import Task

class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'priority', 'user')
    search_fields = ('title', 'description')
    list_filter = ('status', 'priority')
    ordering = ("-due_date",)

admin.site.site_header = "پنل مدیریت پروژه من"
admin.site.site_title = "پنل مدیریت ادمین"
admin.site.index_title = "به پنل مدیریت ادمین خوش امدید"
admin.site.register(Task, TaskAdmin)