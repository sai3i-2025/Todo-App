from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='task-list'),
    path('create/', views.create_task, name='create-task'),
    path('delete/<int:id>', views.delete_task, name='delete-task'),
    path('update/<int:id>/', views.update_task, name='update-task'),
    path('register/',views.register,name='register')


]
