from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("in progress", "In Progress"),
        ("completed", "Completed")
    ]
    status = models.CharField(default="pending",max_length=20, choices=STATUS_CHOICES)
    PRIORITY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High")
    ]
    priority = models.CharField(max_length=20, default="medium", choices=PRIORITY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField(blank=True, null=True)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    class Meta:
        verbose_name = "کارهای روزمره" 
        verbose_name_plural = "مدیریت کارها"

    def __str__(self):
        return self.title

    @property
    def status_color(self):
        colors = {
            "pending": "danger",
            "in progress": "info",
            "completed": "success",
        }

        return colors.get(self.status, "secondary")

    @property
    def priority_color(self):
        colors = {
            "low": "success",
            "medium": "warning",
            "high": "danger"
        }

        return colors.get(self.priority, "secondary")