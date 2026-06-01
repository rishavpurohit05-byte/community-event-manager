from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView
from django.contrib import messages
from django.urls import reverse
from django.utils import timezone
from .models import Booking, TicketType
from events.models import Event
from .forms import BookingForm


@login_required
def book_event(request, event_id):
    event = get_object_or_404(Event, pk=event_id, status='published')
    if event.registration_deadline and event.registration_deadline < timezone.now():
        messages.error(request, 'Registration deadline has passed.')
        return redirect('event_detail', slug=event.slug)
    if event.is_full:
        messages.error(request, 'This event is fully booked.')
        return redirect('event_detail', slug=event.slug)
    if request.method == 'POST':
        form = BookingForm(request.POST, event=event)
        if form.is_valid():
            ticket_type = form.cleaned_data['ticket_type']
            quantity = form.cleaned_data['quantity']
            if not ticket_type.available:
                messages.error(request, 'Selected ticket type is sold out.')
                return render(request, 'bookings/book_event.html', {'form': form, 'event': event})
            if quantity > ticket_type.max_per_order:
                messages.error(request, f'Maximum {ticket_type.max_per_order} tickets per order.')
                return render(request, 'bookings/book_event.html', {'form': form, 'event': event})
            booking = form.save(commit=False)
            booking.user = request.user
            booking.event = event
            booking.status = 'confirmed'
            booking.payment_status = 'paid'
            booking.save()
            messages.success(request, 'Booking confirmed successfully!')
            return redirect('booking_detail', pk=booking.pk)
    else:
        form = BookingForm(event=event)
    return render(request, 'bookings/book_event.html', {'form': form, 'event': event})


class MyBookingsView(LoginRequiredMixin, ListView):
    model = Booking
    template_name = 'bookings/my_bookings.html'
    context_object_name = 'bookings'
    paginate_by = 10

    def get_queryset(self):
        return Booking.objects.filter(
            user=self.request.user,
            status__in=['confirmed', 'pending'],
            event__end_date__gte=timezone.now()
        ).select_related('event', 'ticket_type').order_by('-booking_date')


class BookingDetailView(LoginRequiredMixin, DetailView):
    model = Booking
    template_name = 'bookings/booking_detail.html'
    context_object_name = 'booking'

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user).select_related(
            'event', 'ticket_type', 'event__category'
        ).prefetch_related('payments')


@login_required
def cancel_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if booking.status == 'cancelled':
        messages.warning(request, 'This booking is already cancelled.')
        return redirect('my_bookings')
    if request.method == 'POST':
        booking.status = 'cancelled'
        booking.payment_status = 'refunded'
        booking.save()
        messages.success(request, 'Booking cancelled successfully.')
        return redirect('my_bookings')
    return render(request, 'bookings/cancel_booking.html', {'booking': booking})


class BookingHistoryView(LoginRequiredMixin, ListView):
    model = Booking
    template_name = 'bookings/booking_history.html'
    context_object_name = 'bookings'
    paginate_by = 10

    def get_queryset(self):
        return Booking.objects.filter(
            user=self.request.user,
            event__end_date__lt=timezone.now()
        ).select_related('event', 'ticket_type').order_by('-booking_date')
