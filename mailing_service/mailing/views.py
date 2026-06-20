from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.utils import timezone
from .models import Mailing, Message, MailRecipient, MailingLog
from django.views.generic import ListView, DetailView, UpdateView, DeleteView, View, CreateView
from django.core.exceptions import PermissionDenied
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import get_user_model
from .forms import MailingForm, MailRecipientForm, MessageForm
from users.mixins import VerifiedEmailRequiredMixin



User = get_user_model()

# Create your views here.
def index(request):
    now = timezone.now()

    total_mailings = Mailing.objects.count()
    active_mailings = Mailing.objects.filter(
        start_time__lte=now,
        end_time__gte=now
    ).count()
    total_recipients = MailRecipient.objects.count()

    successful_attempts = MailingLog.objects.filter(status=MailingLog.STATUS_SUCCESS).count()
    failed_attempts = MailingLog.objects.filter(status=MailingLog.STATUS_FAILED).count()

    total_sent_messages = successful_attempts

    context = {
        'total_mailings': total_mailings,
        'active_mailings': active_mailings,
        'total_recipients': total_recipients,
        'successful_attempts': successful_attempts,
        'failed_attempts': failed_attempts,
        'total_sent_messages': total_sent_messages,
    }

    return render(request, 'mailing/index.html', context)

class ManagerRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.groups.filter(name='Менеджеры').exists() or self.request.user.is_staff

class UserListView(VerifiedEmailRequiredMixin, ManagerRequiredMixin, ListView):
    model = User
    template_name = 'mailing/user_list.html'
    context_object_name = 'users'

class ToggleMailingBlockView(VerifiedEmailRequiredMixin, ManagerRequiredMixin, View):
    def post(self, request, pk):
        mailing = get_object_or_404(Mailing, pk=pk)
        mailing.is_blocked = not mailing.is_blocked
        mailing.save()
        return redirect('mailing:mailing_list')

class ToggleUserActiveView(VerifiedEmailRequiredMixin, ManagerRequiredMixin, View):
    def post(self, request, pk):
        user_to_toggle = get_object_or_404(User, pk=pk)
        if not user_to_toggle.is_superuser:
            user_to_toggle.is_active = not user_to_toggle.is_active
            user_to_toggle.save()
        return redirect('mailing:user_list')

class MailingListView(VerifiedEmailRequiredMixin, ListView):
    model = Mailing
    template_name = 'mailing/mailing_list.html'

    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.user
        if user.groups.filter(name='Менеджеры').exists() or user.is_staff:
            return queryset
        return queryset.filter(owner=user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_manager'] = self.request.user.groups.filter(name='Менеджеры').exists()
        return context


class MailingUpdateView(VerifiedEmailRequiredMixin, UpdateView):
    model = Mailing
    form_class = MailingForm
    template_name = 'mailing/mailing_form.html'
    success_url = reverse_lazy('mailing:mailing_list')

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)

class MailingDeleteView(VerifiedEmailRequiredMixin, DeleteView):
    model = Mailing
    template_name = 'mailing/mailing_confirm_delete.html'
    success_url = reverse_lazy('mailing:mailing_list')

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)

class MailingCreateView(VerifiedEmailRequiredMixin, CreateView):
    model = Mailing
    form_class = MailingForm
    template_name = 'mailing/mailing_form.html'
    success_url = reverse_lazy('mailing:mailing_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class MessageListView(VerifiedEmailRequiredMixin, ListView):
    model = Message
    template_name = 'mailing/message_list.html'

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)

class MessageCreateView(VerifiedEmailRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing/message_form.html'
    success_url = reverse_lazy('mailing:message_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class RecipientListView(VerifiedEmailRequiredMixin, ListView):
    model = MailRecipient
    template_name = 'mailing/recipient_list.html'

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)

class RecipientCreateView(VerifiedEmailRequiredMixin, CreateView):
    model = MailRecipient
    form_class = MailRecipientForm
    template_name = 'mailing/mailrecipient_form.html'
    success_url = reverse_lazy('mailing:recipient_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class MessageUpdateView(VerifiedEmailRequiredMixin, UpdateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing/message_form.html'
    success_url = reverse_lazy('mailing:message_list')

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)

class MessageDeleteView(VerifiedEmailRequiredMixin, DeleteView):
    model = Message
    template_name = 'mailing/mailing_confirm_delete.html'
    success_url = reverse_lazy('mailing:message_list')

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)

class RecipientUpdateView(VerifiedEmailRequiredMixin, UpdateView):
    model = MailRecipient
    form_class = MailRecipientForm
    template_name = 'mailing/mailrecipient_form.html'
    success_url = reverse_lazy('mailing:recipient_list')

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)

class RecipientDeleteView(VerifiedEmailRequiredMixin, DeleteView):
    model = MailRecipient
    template_name = 'mailing/mailing_confirm_delete.html'
    success_url = reverse_lazy('mailing:recipient_list')

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)