from django.shortcuts import render

# Create your views here.
def home(request):
    courses={}
    courses["course1"]="Full Stack Python Django"
    courses["course2"]="MERN Stack"
    courses["course3"]="Cyber Security"
    courses["course4"]="Data Analysis with Power BI"
    courses["course5"]="Digital Marketing"
    courses["course6"]="Software Testing"
    return render(request,"index.html",courses)