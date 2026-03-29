from django.shortcuts import render
from .models import Student
from .forms import StudentForm

# Create your views here.
def home(request):
   

   return render(request,"index.html",{"myform":StudentForm})

def add_student(request):
 if request.method=="POST":
    
    std_obj=StudentForm(request.POST)
    if std_obj.is_valid:
        std_obj.save()
        std_form=StudentForm()
        return render(request,"index.html",{"myform":std_form,"msg":"student record inserted successfully"})
    else:
        std_form=StudentForm()
        return render(request,"index.html",{"myform":std_form})