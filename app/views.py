from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login

def home(request):
    return render(request,'index.html')

def register_page(request):
    if request.method=='POST':
        a=request.POST.get('username')
        b=request.POST.get('passwd')
        User.objects.create_user(username=a,password=b)
        return redirect('login_page')
    return render(request,'register.html')

def login_page(request):
    if request.method=='POST':
        a=request.POST.get('username')
        b=request.POST.get('passwd')
        c=authenticate(username=a,password=b)
        if c:
            login(request,c)
            return redirect('home')
        else:
             return redirect('register_page')
    return render (request, 'login.html')