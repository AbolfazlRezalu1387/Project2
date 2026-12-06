from django.contrib import admin
from django.urls import path
from core.views import home, create_task, edit_task, delete_task, register, task_list, task_list_api, task_detail_api
from django.contrib.auth import views as auth_views
from core.forms import LoginForm

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", home, name="home"),
    path("tasks/create/", create_task, name="task_create"),
    path("tasks/<int:task_id>/edit/", edit_task, name="task_edit"),
    path("tasks/<int:task_id>/delete/", delete_task, name="task_delete"),
    path("register/", register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="core/login.html", authentication_form=LoginForm), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("tasks/", task_list, name="tasks_list"),
    path("api/tasks/", task_list_api, name="tasks_api"),
    path("api/tasks/<int:task_id>/", task_detail_api, name="task_detail_api")
]
