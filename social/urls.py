from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.feed_view, name='feed'),
    path('follow/<int:user_id>/', views.toggle_follow, name='toggle_follow'),
    path('login/', auth_views.LoginView.as_view(template_name='social/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='social/logout.html'), name='logout'),
    path('register/', views.register_view, name='register'),
]