from django.urls import path
from . import views

urlpatterns = [
    path("", views.index),
    path("add", views.add_employee),
    path("list",views.list_employees),
    path("change",views.update_details),
    path("remove",views.delete_employee)
]
