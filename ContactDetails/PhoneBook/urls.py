from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('Home1', views.addcontact, name='adddetails'),
    path('Home2', views.updatecontact, name='updatecontact'),
    path('Home3', views.display, name='showdetails'),
]
