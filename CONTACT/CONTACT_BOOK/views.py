from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Contactbook

# ---------------------- AUTH VIEWS ---------------------- #

def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "signup.html", {"error": "Username already exists!"})

        User.objects.create_user(username=username, password=password)
        return redirect("login")

    return render(request, "signup.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            return render(request, "login.html", {"error": "Invalid username or password!"})
    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("login")

# ---------------------- MAIN APP VIEWS ---------------------- #

@login_required(login_url="login")
def home(request):
    return render(request, "Home.html")

@login_required(login_url="login")
def addcontact(request):
    responseDic = {}
    try:
        nm = request.POST['name']
        pn = request.POST['phno']
        conList = Contactbook.objects.all()
        for i in conList:
            if nm == i.name:
                responseDic["msg1"] = "Name already exists!"
                responseDic["obj"] = Contactbook.objects.all()
                return render(request, "Home.html", responseDic)
        contactlist = Contactbook(name=nm, phone=pn)
        contactlist.save()
        responseDic["msg1"] = "Contact added"
        responseDic["obj"] = Contactbook.objects.all()
        return render(request, "Home.html", responseDic)
    except Exception:
        responseDic["msg1"] = "Contact cannot be added"
        return render(request, "Home.html", responseDic)

@login_required(login_url="login")
def updatecontact(request):
    responseDic = {}
    try:
        data = request.POST['opr']
        if data == 'Update Name':
            oldName = request.POST['oldname']
            newName = request.POST['newname']
            contactList = Contactbook.objects.get(name=oldName)
            contacts = Contactbook.objects.all()
            for i in contacts:
                if newName == i.name:
                    responseDic["msg4"] = "Name already exists!!"
                    return render(request, "Home.html", responseDic)
            contactList.name = newName
            contactList.save()
            responseDic["msg3"] = "Name Updated.."
            return render(request, "Home.html", responseDic)

        elif data == 'Update Phone Number':
            Name = request.POST['name']
            phno = request.POST['phoneno']
            contactList = Contactbook.objects.get(name=Name)
            contactList.phone = phno
            contactList.save()
            responseDic["msg3"] = "Phone Number Updated.."
            return render(request, "Home.html", responseDic)
        else:
            return render(request, "Home.html")
    except Exception as e:
        print(e)
        responseDic["msg3"] = "Contact cannot be updated"
        return render(request, "Home.html", responseDic)

@login_required(login_url="login")
def display(request):
    responseDic = {"obj1": Contactbook.objects.all()}
    return render(request, "Home.html", responseDic)
