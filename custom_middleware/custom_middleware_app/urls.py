from django.urls import path
from .import Home
urlpatterns=[
    path("",Home,name="home")
]

