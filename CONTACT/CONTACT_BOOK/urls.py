from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("Home1/", views.addcontact, name="adddetails"),           # ✅ changed Home1 → add/
    path("Home2/", views.updatecontact, name="updatedetails"),  # ✅ changed Home2 → update/
    path("Home3/", views.display, name="showdetails"),         # ✅ changed Home3 → display/

    # Authentication routes
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
]
