from django.urls import path
from . import views

app_name = 'dashboards'

urlpatterns = [
    path('', views.UserDashboardView.as_view(), name='user_dashboard'),
    path('admin/', views.AdminDashboardView.as_view(), name='admin_dashboard'),
]
