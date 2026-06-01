from django.contrib import admin
from .models import Forum, Discussion, Comment, Group

@admin.register(Forum)
class ForumAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    list_display = ['title', 'discussion_count', 'is_active', 'created_at']
    list_filter = ['is_active']

@admin.register(Discussion)
class DiscussionAdmin(admin.ModelAdmin):
    list_display = ['title', 'forum', 'author', 'comment_count', 'is_pinned', 'is_closed', 'created_at']
    list_filter = ['is_pinned', 'is_closed']

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'discussion', 'created_at', 'is_edited']

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ['name', 'created_by', 'member_count', 'is_public', 'created_at']
    list_filter = ['is_public']
