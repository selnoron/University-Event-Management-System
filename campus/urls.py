from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from events import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", LoginView.as_view(template_name="login.html")),
    path("logout/", LogoutView.as_view()),
    path("events/<int:pk>/", views.change),
    path("events/<int:pk>/roster/", views.roster),
]
