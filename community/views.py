from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView
from django.db.models import F
from django.contrib import messages
from django.urls import reverse_lazy
from .models import Forum, Discussion, Comment, Group
from .forms import DiscussionForm, CommentForm


class ForumListView(ListView):
    model = Forum
    template_name = 'community/forum_list.html'
    context_object_name = 'forums'

    def get_queryset(self):
        return Forum.objects.filter(is_active=True).prefetch_related('discussions')


class ForumDiscussionView(ListView):
    model = Discussion
    template_name = 'community/discussion_list.html'
    context_object_name = 'discussions'
    paginate_by = 20

    def get_queryset(self):
        self.forum = get_object_or_404(Forum, slug=self.kwargs['slug'])
        return Discussion.objects.filter(forum=self.forum).select_related(
            'author'
        ).prefetch_related('comments')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['forum'] = self.forum
        return context


class DiscussionDetailView(DetailView):
    model = Discussion
    template_name = 'community/discussion_detail.html'
    context_object_name = 'discussion'

    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        Discussion.objects.filter(pk=obj.pk).update(views=F('views') + 1)
        obj.refresh_from_db(fields=['views'])
        return obj

    def get_queryset(self):
        return Discussion.objects.select_related('author', 'forum').prefetch_related(
            'comments__author'
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['comment_form'] = CommentForm()
        return context

    def post(self, request, *args, **kwargs):
        discussion = self.get_object()
        if not request.user.is_authenticated:
            messages.error(request, 'You must be logged in to comment.')
            return redirect('login')
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.discussion = discussion
            comment.author = request.user
            comment.save()
            messages.success(request, 'Comment added successfully.')
        return redirect('discussion_detail', pk=discussion.pk)


class CreateDiscussionView(LoginRequiredMixin, CreateView):
    model = Discussion
    form_class = DiscussionForm
    template_name = 'community/create_discussion.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        forum_pk = self.kwargs.get('forum_pk')
        form.instance.forum = get_object_or_404(Forum, pk=forum_pk)
        messages.success(self.request, 'Discussion created successfully!')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('discussion_detail', kwargs={'pk': self.object.pk})


class GroupListView(ListView):
    model = Group
    template_name = 'community/group_list.html'
    context_object_name = 'groups'

    def get_queryset(self):
        return Group.objects.filter(is_public=True).prefetch_related('members')


class GroupDetailView(DetailView):
    model = Group
    template_name = 'community/group_detail.html'
    context_object_name = 'group'

    def get_queryset(self):
        return Group.objects.filter(is_public=True).prefetch_related('members')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['is_member'] = self.object.members.filter(id=self.request.user.id).exists()
        return context


@login_required
def join_group(request, slug):
    group = get_object_or_404(Group, slug=slug)
    if group.members.filter(id=request.user.id).exists():
        messages.warning(request, 'You are already a member of this group.')
    else:
        group.members.add(request.user)
        messages.success(request, f'You have joined {group.name}!')
    return redirect('group_detail', slug=group.slug)
