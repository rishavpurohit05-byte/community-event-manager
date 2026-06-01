from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import TemplateView
from django.db.models import Count, Sum, Q
from django.db.models.functions import TruncWeek
from django.utils import timezone
from django.contrib.auth.models import User
from bookings.models import Booking
from events.models import Event
from notifications.models import Notification


class UserDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['upcoming_bookings'] = Booking.objects.filter(
            user=user,
            status='confirmed',
            event__end_date__gte=timezone.now()
        ).select_related('event', 'ticket_type').order_by('event__start_date')[:5]
        context['past_bookings'] = Booking.objects.filter(
            user=user,
            event__end_date__lt=timezone.now()
        ).select_related('event', 'ticket_type').order_by('-event__end_date')[:5]
        context['recent_notifications'] = Notification.objects.filter(
            user=user, is_read=False
        )[:5]
        context['total_notifications'] = Notification.objects.filter(
            user=user, is_read=False
        ).count()
        return context


class AdminDashboardView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = 'admin_panel/admin_dashboard.html'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.profile.is_organizer

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_users'] = User.objects.count()
        context['total_events'] = Event.objects.count()
        context['total_bookings'] = Booking.objects.filter(status='confirmed').count()
        context['total_revenue'] = Booking.objects.filter(
            payment_status='paid'
        ).aggregate(total=Sum('total_price'))['total'] or 0
        context['event_stats'] = Event.objects.aggregate(
            total=Count('id'),
            published=Count('id', filter=Q(status='published')),
            draft=Count('id', filter=Q(status='draft')),
            cancelled=Count('id', filter=Q(status='cancelled')),
            completed=Count('id', filter=Q(status='completed')),
        )
        context['recent_bookings'] = Booking.objects.filter(
            status='confirmed'
        ).select_related('user', 'event', 'ticket_type').order_by('-booking_date')[:10]
        context['upcoming_events'] = Event.objects.filter(
            status='published', start_date__gte=timezone.now()
        ).select_related('category').order_by('start_date')[:5]
        context['weekly_bookings'] = Booking.objects.filter(
            status='confirmed'
        ).annotate(
            week=TruncWeek('booking_date')
        ).values('week').annotate(count=Count('id')).order_by('week')
        return context
