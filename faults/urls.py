from django.urls import path
from . import views

app_name = "faults"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),         # homepage: /
    path("task_status/", views.home, name="task_status"),
    path("home/", views.home, name="home"),              # home page: /home/
    path("api/faults/", views.FaultListView.as_view(), name="fault_list"),
    path("api/faults/<int:pk>/assign/", views.assign_fault, name="assign_fault"),
    path("api/tasks/", views.TaskStatusListView.as_view(), name="task_status"),
]
