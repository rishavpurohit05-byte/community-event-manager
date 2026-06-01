from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('my/', views.MyBookingsView.as_view(), name='my_bookings'),
    path('history/', views.BookingHistoryView.as_view(), name='booking_history'),
    path('event/<int:event_id>/', views.book_event, name='book_event'),
    path('<int:pk>/', views.BookingDetailView.as_view(), name='booking_detail'),
    path('<int:pk>/cancel/', views.cancel_booking, name='cancel_booking'),
]
