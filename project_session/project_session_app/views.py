from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth import  authenticate,login,logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User 

# Create your views here.
def user_login(request):
    if 'username' in request.session:
        return redirect('home')
    if request.method=='POST':
        uname=request.POST["username"]
        pwd=request.POST['password']
        user=authenticate(username=uname,password=pwd)
        if user is not None:
            request.session['username']=uname
            login(request,user)
            return redirect('home')
        else:
            return render(request,"login.html",{'msg1':'Invalid user credentials'})
    return render(request,"login.html")

def home(request):
    if 'username' in request.session:
        return render(request,'sample.html')
    return redirect('user_login')

def user_logout(request):
    if 'username' in request.session:
        request.session.flush()
    return redirect('user_login')
