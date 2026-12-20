from django.contrib.auth.views import LoginView
from django.urls import reverse
from .perfis import pode_acessar_painel

class LoginNUARTE(LoginView):
    def get_default_redirect_url(self):
        if pode_acessar_painel(self.request.user):
            return reverse("dashboard:dashboard")
        return reverse("nuarte:index")