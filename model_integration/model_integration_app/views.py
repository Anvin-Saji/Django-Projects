from django.shortcuts import render
from .models import Employee

# Create your views here.
def index(request):
    return render(request,"home.html")
def add_employee(request):
    nm=request.POST["empname"]
    en=request.POST["eno"]
    addr=request.POST["address"]
    mn=request.POST["mno"]
    try:
        emp=Employee(name=nm,emp_no=en,address=addr,mobileno=mn)
        emp.save()
        return render(request,"home.html",{"msg1":"Employee models added successfully"})
    except Exception as E:
        print(E)
        return render(request,"homee.html",{"msg1":"Employee failed to add"})
def list_employees(request):
        emp_list=Employee.objects.all()
        return render(request,"home.html",{"emp":emp_list})
def update_details(request):
    try:
        nm=request.POST["empname"]
        mn=request.POST["mno"]
        emp_obj=Employee.objects.get(name=nm)
        emp_obj.mobileno=mn
        emp_obj.save()
        return render(request,"home.html",{"msg2":"Employee mobile number updated"})
    except Exception as E:
        return render(request,"home.html",{"msg2":"Employee's mobile number is not updated"})
def delete_employee(request):
    try:
        nm=request.POST["empname"]
        emp_obj=Employee.objects.get(name=nm)
        emp_obj.delete()
        return render(request,"home.html",{"msg3":"Employee deleted"})
    except Exception as E:
        print(E)
        return render(request,"home.html",{"msg3":"Employee not deleted"})
    