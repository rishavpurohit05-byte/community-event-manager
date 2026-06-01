from django.contrib import admin
from .models import Category, Speaker, Event, EventSession

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ['name', 'description']

@admin.register(Speaker)
class SpeakerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'expertise']
    search_fields = ['name', 'email']

class EventSessionInline(admin.TabularInline):
    model = EventSession
    extra = 1

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    list_display = ['title', 'category', 'event_type', 'start_date', 'status', 'organizer']
    list_filter = ['status', 'event_type', 'category']
    search_fields = ['title', 'description']
    inlines = [EventSessionInline]
    date_hierarchy = 'start_date'
