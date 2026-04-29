from django.shortcuts import render, redirect , get_object_or_404
from tasks.models import *
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from tasks.form import *
# Create your views here.

def register(request):
    if request.method == "POST":
        full_name = request.POST.get('full_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        

        if password == confirm_password:
            CustomUserInfoModel.objects.create_user(
                full_name = full_name,
                username= username,
                email= email,
                password= password
            )
            return redirect('login')
    return render(request, 'register.html')

def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username = username , password= password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            print("Invalid")

    return render(request,'login.html')

@login_required
def home_page(request):


    return render(request,'home.html')

@login_required
def logout_page(request):
    logout(request)

    return redirect('login')

def task_list(request):
    task_data = TaskModel.objects.all()

    context = {
        'task_data' : task_data
    }

    return render(request,'task_list.html', context)

def add_task(request):

    if request.method == "POST":
        form_data = TaskForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('task_list')



    form_data = TaskForm()

    context ={
        'form_data' : form_data,
        'f_title' : 'Add Task Info',
        'btn_name' : 'Add Task',
    }

    return render(request,'master/base_form.html', context)

def update_task(request, id):

    task_data = get_object_or_404(TaskModel, id = id)
    if request.method == "POST":
        form_data = TaskForm(request.POST, instance=task_data)
        if form_data.is_valid():
            form_data.save()
            return redirect('task_list')

    form_data = TaskForm(instance=task_data)

    context ={
        'form_data' : form_data,
        'f_title' : 'Update Task Info',
        'btn_name' : 'Update Task',
    }
    return render(request,'master/base_form.html', context)

def delete_task(request, id):

    get_object_or_404(TaskModel, id = id).delete()
    return redirect('task_list')

def view_task(request, id):

    task_data = get_object_or_404(TaskModel, id = id)
    context ={
        'task_data' : task_data
    }


    return render (request, 'view_task.html', context)






    return render(request, 'master/base_form.html', context)

