from django.contrib import admin
from .models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'location', 'is_organizer', 'member_since']
    list_filter = ['is_organizer']
    search_fields = ['user__username', 'user__email', 'phone']
