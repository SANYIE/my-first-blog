from django.shortcuts import render, redirect
from .models import Post
from . forms import postForm, RegistrationForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
# Create your views here.
def home(request):
    
    return render(request, "home.html")

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = RegistrationForm()

    return render(request, "register.html", {'form':form})

def login_view(request):
    if request.method =='POST':

        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('project1:home')
            ...
        else:
            # Return an 'invalid login' error message.
            ...

def display(request):
    todo_info = Post.objects.all().order_by('-created_date')
    return render(request, 'display.html',{'todo_info':todo_info})


def add_task(request):
   
    if request.method == 'POST':
        form = postForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('project1:display')

           
    else:
        form =postForm()
    return render(request, "add_task.html" ,{'form':form})