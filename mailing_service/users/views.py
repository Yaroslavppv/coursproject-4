import secrets
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import CreateView
from django.urls import reverse_lazy, reverse
from django.core.mail import send_mail
from django.contrib.auth import get_user_model
from .forms import UserRegisterForm

User = get_user_model()


class RegisterView(CreateView):
    model = User
    form_class = UserRegisterForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        user = form.save(commit=False)
        user.is_active = True
        user.is_verified = False

        token = secrets.token_hex(16)
        user.email_verification_token = token
        user.save()

        host = self.request.get_host()
        url = f"http://{host}{reverse('users:verify_email', args=[token])}"

        send_mail(
            subject="Подтверждение регистрации",
            message=f"Для подтверждения вашего Email перейдите по ссылке: {url}",
            from_email=getattr(settings, 'DEFAULT_FROM_EMAIL'),
            recipient_list=[user.email]
        )

        return super().form_valid(form)


def verify_email(request, token):
    """Контроллер для активации/верификации аккаунта при клике на ссылку"""
    user = get_object_or_404(User, email_verification_token=token)
    user.is_verified = True
    user.email_verification_token = None
    user.save()
    return render(request, 'users/verification_success.html')

def verify_email_alert(request):
    return render(request, 'users/verify_email_alert.html')

