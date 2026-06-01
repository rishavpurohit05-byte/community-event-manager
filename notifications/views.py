from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, DetailView
from django.contrib import messages
from django.urls import reverse, reverse_lazy
from django.db.models import Q
from .models import Notification, Message
from .forms import MessageForm


class NotificationListView(LoginRequiredMixin, ListView):
    model = Notification
    template_name = 'notifications/notification_list.html'
    context_object_name = 'notifications'
    paginate_by = 20

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


@login_required
def mark_notification_read(request, pk):
    notification = get_object_or_404(Notification, pk=pk, user=request.user)
    notification.is_read = True
    notification.save(update_fields=['is_read'])
    if notification.link:
        return redirect(notification.link)
    return redirect('notification_list')


class MessageInboxView(LoginRequiredMixin, ListView):
    model = Message
    template_name = 'notifications/message_inbox.html'
    context_object_name = 'messages'
    paginate_by = 20

    def get_queryset(self):
        return Message.objects.filter(
            recipient=self.request.user, parent__isnull=True
        ).select_related('sender').order_by('-sent_at')


class MessageSentView(LoginRequiredMixin, ListView):
    model = Message
    template_name = 'notifications/message_sent.html'
    context_object_name = 'messages'
    paginate_by = 20

    def get_queryset(self):
        return Message.objects.filter(
            sender=self.request.user, parent__isnull=True
        ).select_related('recipient').order_by('-sent_at')


class ComposeMessageView(LoginRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'notifications/compose_message.html'
    success_url = reverse_lazy('message_inbox')

    def form_valid(self, form):
        form.instance.sender = self.request.user
        response = super().form_valid(form)
        Notification.objects.create(
            user=self.object.recipient,
            title=f'New message from {self.request.user.username}',
            message=self.object.subject,
            notification_type='system',
            link=reverse('message_detail', kwargs={'pk': self.object.pk})
        )
        messages.success(self.request, 'Message sent successfully!')
        return response


class MessageDetailView(LoginRequiredMixin, DetailView):
    model = Message
    template_name = 'notifications/message_detail.html'
    context_object_name = 'message'

    def get_queryset(self):
        return Message.objects.filter(
            Q(sender=self.request.user) | Q(recipient=self.request.user)
        ).select_related('sender', 'recipient')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.object.recipient == self.request.user and not self.object.is_read:
            Message.objects.filter(pk=self.object.pk).update(is_read=True)
            self.object.refresh_from_db(fields=['is_read'])
        context['replies'] = Message.objects.filter(parent=self.object).select_related('sender', 'recipient')
        context['form'] = MessageForm()
        return context

    def post(self, request, *args, **kwargs):
        message = self.get_object()
        form = MessageForm(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.sender = request.user
            reply.parent = message
            if message.sender == request.user:
                reply.recipient = message.recipient
            else:
                reply.recipient = message.sender
            reply.subject = f'Re: {message.subject}'
            reply.save()
            Notification.objects.create(
                user=reply.recipient,
                title=f'Reply from {request.user.username}',
                message=reply.subject,
                notification_type='system',
                link=reverse('message_detail', kwargs={'pk': message.pk})
            )
            messages.success(request, 'Reply sent!')
        return redirect('message_detail', pk=message.pk)
