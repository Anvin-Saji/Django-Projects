from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('accounts/login/', views.loginview, name='login'),
    path('logout/', views.logout_view, name='logout'),  # ✅ added trailing slash & name
    path('accounts/sign_up/', views.sign_up, name='signup'),
    path('reset/', views.Resethome, name='reset'),  # ✅ added trailing slash
    path('passwordreset/', views.resetPassword, name='passwordreset'),  # ✅ added trailing slash
]
