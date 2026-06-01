from django.urls import path
from . import views

app_name = 'community'

urlpatterns = [
    path('', views.ForumListView.as_view(), name='forum_list'),
    path('forum/<slug:slug>/', views.ForumDiscussionView.as_view(), name='discussion_list'),
    path('discussion/<int:pk>/', views.DiscussionDetailView.as_view(), name='discussion_detail'),
    path('discussion/new/<int:forum_pk>/', views.CreateDiscussionView.as_view(), name='create_discussion'),
    path('groups/', views.GroupListView.as_view(), name='group_list'),
    path('groups/<slug:slug>/', views.GroupDetailView.as_view(), name='group_detail'),
    path('groups/<slug:slug>/join/', views.join_group, name='join_group'),
]
