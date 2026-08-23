from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.feed_view, name='feed'),
    path('follow/<int:user_id>/', views.toggle_follow, name='toggle_follow'),
    path('welcome/', views.welcome_view, name='welcome'),
    path('login/', auth_views.LoginView.as_view(template_name='social/login.html'), name='login'),
    path('logout-confirm/', views.logout_confirmation_view, name='logout_confirm'),
    path('logout/', auth_views.LogoutView.as_view(next_page='welcome'), name='logout'),
    path('register/', views.register_view, name='register'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    path('explore/', views.explore_view, name='explore'),
    path('settings/password/', auth_views.PasswordChangeView.as_view(template_name='social/password_change.html'), name='password_change'),
    path('settings/password/done/', auth_views.PasswordChangeDoneView.as_view(template_name='social/password_change_done.html'), name='password_change_done'),
    path('settings/', views.settings_view, name='settings'),
    path('settings/delete/', views.delete_account_view, name='delete_account'),
    path('groups/', views.groups_list_view, name='groups_list'),
    path('groups/join/<int:group_id>/', views.join_group_view, name='join_group'),
    path('groups/<int:group_id>/', views.group_detail_view, name='group_detail'),
    path('like/<int:post_id>/', views.toggle_like_view, name='toggle_like'),
    path('comment/<int:post_id>/', views.comment_view, name='comment'),
]