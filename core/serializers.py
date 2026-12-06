from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from core.models import Task

class TaskSerializer(ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "description", "status", "priority", "created_at", "due_date"]

        read_only_fields = ["id", "created_at"]

    def validate(self, attrs):
        if "title" in attrs and "description" in attrs:
            if attrs.get("title") == attrs.get("description"):
                raise serializers.ValidationError("title shude not title equle description")
            else:
                return attrs
        else:
            return attrs