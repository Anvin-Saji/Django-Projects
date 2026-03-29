from django.shortcuts import render
from django.views import View
from django.http import HttpResponse

# Create your views here.
class MyView(View):
    def get(self,request):
        return HttpResponse("received a response using get method")
    def post(self,request):
        return HttpResponse("received a request using post method")