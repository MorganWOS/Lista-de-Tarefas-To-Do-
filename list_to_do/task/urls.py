from django.urls import path
from . import views

app_name = 'task'

urlpatterns = [
    path('tasks/', views.task_list),
    path('tasks/<int:pk>/', views.task_detail),
]
