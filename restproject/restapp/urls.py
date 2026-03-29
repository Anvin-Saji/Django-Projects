from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product-list/', views.showall, name='product-list'),
    path('product-view/<int:pk>/', views.singleprodview, name='product-view'),
    path('product-create/', views.Createproduct, name='product-create'),
    path('product-update/<int:pk>/', views.Updateproduct, name='product-update'),
    path('product-delete/<int:pk>/', views.Deleteproduct, name='product-delete'),
]
