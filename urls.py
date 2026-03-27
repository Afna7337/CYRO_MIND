from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'), # Default route (Patient)
    path('login/', views.login_view, name='patient_login'),
    path('register/', views.register_view, name='register'),
    path('admin-portal/login/', views.admin_login_view, name='admin_login'),
    path('admin-portal/register/', views.admin_register_view, name='admin_register'),
    path('logout/', views.logout_user, name='logout'),
    path('dashboard/', views.dashboard_redirect, name='dashboard_redirect'),
]
