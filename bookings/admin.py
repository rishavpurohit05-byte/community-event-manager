from django.contrib import admin
from .models import TicketType, Booking, Payment

@admin.register(TicketType)
class TicketTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'event', 'price', 'quantity', 'is_active']
    list_filter = ['is_active', 'event']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['booking_ref', 'user', 'event', 'ticket_type', 'quantity', 'total_price', 'status', 'payment_status', 'checked_in']
    list_filter = ['status', 'payment_status', 'checked_in']
    search_fields = ['booking_ref', 'user__username', 'event__title']

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['booking', 'amount', 'payment_method', 'status', 'paid_at']
    list_filter = ['status', 'payment_method']
