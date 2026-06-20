from django.contrib.auth import logout
from django.contrib.auth.mixins import AccessMixin
from django.shortcuts import redirect


class VerifiedEmailRequiredMixin(AccessMixin):
    """Миксин, который блокирует доступ к страницам, если Email не подтвержден"""

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if not request.user.is_verified:
            logout(request)
            return redirect('users:verify_email_alert')

        return super().dispatch(request, *args, **kwargs)
