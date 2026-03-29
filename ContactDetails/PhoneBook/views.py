from django.shortcuts import render
from .models import ContactBook

def home(request):
    return render(request, "Home.html")

def addcontact(request):
    responseDic = {}
    try:
        nm = request.POST["name"]
        pn = request.POST["phno"]
        if ContactBook.objects.filter(name=nm).exists():
            responseDic['msg1'] = "Name already exists!!"
        else:
            ContactBook.objects.create(name=nm, phone=pn)
            responseDic['msg1'] = "Contact added"
        responseDic['obj'] = ContactBook.objects.all()
        return render(request, "Home.html", responseDic)
    except Exception as e:
        print(e)
        responseDic["msg2"] = "Contact cannot be added"
        return render(request, "Home.html", responseDic)

def updatecontact(request):
    responseDic = {}
    try:
        data = request.POST['opr']
        if data == 'Update Name':
            oldName = request.POST['oldname']
            newName = request.POST['newname']
            if ContactBook.objects.filter(name=newName).exists():
                responseDic['msg4'] = "Name already exists!!"
            else:
                contact = ContactBook.objects.get(name=oldName)
                contact.name = newName
                contact.save()
                responseDic['msg3'] = "Name updated.."
        elif data == 'Update Phone Number':
            Name = request.POST['name']
            phno = request.POST['phoneno']
            contact = ContactBook.objects.get(name=Name)
            contact.phone = phno
            contact.save()
            responseDic['msg3'] = "Phone number updated.."
        responseDic['obj'] = ContactBook.objects.all()
        return render(request, "Home.html", responseDic)
    except Exception as e:
        print(e)
        responseDic["msg3"] = "Contact cannot be updated"
        return render(request, "Home.html", responseDic)

def display(request):
    responseDic = {}
    responseDic["obj1"] = ContactBook.objects.all()
    return render(request, "Home.html", responseDic)
