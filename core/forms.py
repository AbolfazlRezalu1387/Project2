from django.forms import ModelForm
from django import forms
from core.models import Task
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm

class TaskForm(ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "status", "priority", "due_date"]
        widgets = {"title": forms.TextInput(attrs={"placeholder": "Enter task title", "class": "form-control"}),
        "description": forms.Textarea(attrs={"placeholder": "Describe your task...", "class": "form-control"}),
        "status": forms.Select(attrs={"class": "form-select"}),
        "priority": forms.Select(attrs={"class": "form-select"}),
        "due_date": forms.TextInput(attrs={"placeholder": "Choose a date", "class": "form-control"})}

class RegisterForm(UserCreationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={"class": "form-control"})
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )

    class Meta(UserCreationForm.Meta):
        fields = ("username",)

class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        for field_name in ("username", "password"):
            self.fields[field_name].widget.attrs["class"] = "form-control"