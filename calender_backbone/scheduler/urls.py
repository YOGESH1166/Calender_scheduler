from django.urls import path
from .views import add_task, get_day_schedule

urlpatterns = [
    path("tasks/", add_task),          # POST to add task
    path("tasks/schedule/", get_day_schedule),  # GET to get schedule
]
