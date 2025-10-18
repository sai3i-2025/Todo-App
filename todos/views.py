from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Task
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages

@login_required(login_url='login')
def home(request):
    tasks = Task.objects.all()
    search_query = request.GET.get('search')
    if search_query:
        tasks = tasks.filter(title__icontains=search_query)
    context = {'tasks': tasks}
    return render(request, 'todos/main.html', context)


@login_required(login_url='login')
def create_task(request):
    if request.method =='POST':
        title = request.POST.get('title')
        Task.objects.create(title=title)
    return redirect('task-list')


@login_required(login_url='login')
def delete_task(request,id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('task-list')


@login_required(login_url='login')
def update_task(request, id):
    task = Task.objects.get( d=id)
    if request.method == 'POST':
        new_title = request.POST.get('title')
        task.title = new_title
        task.save()
        return redirect('tasks-list')
    context = {'task': task}
    return render(request, 'todo/update_task.html', context)


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if password1 == password2:
            User.objects.create_user(username=username, email=email,password=password1)
            messages.success(request,"Account created successfully!, Please login")
            return redirect('login')

        else:
            messages.error(request, "Password do not match! please try again")

    return render(request, "todos/register.html")



    




  

