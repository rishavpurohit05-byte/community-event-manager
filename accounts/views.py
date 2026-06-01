from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from events.models import Event
from notifications.models import Announcement
from .forms import UserRegisterForm, UserUpdateForm, ProfileForm


def home_view(request):
    events = Event.objects.filter(status='published').select_related('category')[:4]
    announcements = Announcement.objects.filter(is_active=True)[:5]
    return render(request, 'home.html', {
        'events': events,
        'announcements': announcements,
    })


def signup_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your account has been created! You can now log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'registration/signup.html', {'form': form})


@login_required
def profile_view(request):
    return render(request, 'registration/profile.html', {'profile': request.user.profile})


@login_required
def profile_edit_view(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileForm(instance=request.user.profile)
    context = {'u_form': u_form, 'p_form': p_form}
    return render(request, 'registration/profile_edit.html', context)
