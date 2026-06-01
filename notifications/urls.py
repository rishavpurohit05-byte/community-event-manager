from django.urls import path
from . import views

app_name = 'notifications'

urlpatterns = [
    path('', views.NotificationListView.as_view(), name='notifications'),
    path('inbox/', views.MessageInboxView.as_view(), name='message_inbox'),
    path('sent/', views.MessageSentView.as_view(), name='message_sent'),
    path('compose/', views.ComposeMessageView.as_view(), name='compose_message'),
    path('message/<int:pk>/', views.MessageDetailView.as_view(), name='message_detail'),
    path('<int:pk>/read/', views.mark_notification_read, name='mark_read'),
]
