from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Usuario(AbstractUser):
    icone_usuario = models.ImageField(upload_to="icones_usuarios", blank=True)
    email = models.EmailField(unique=True)
    def __str__(self):
        return self.first_name

    # Define qual campo é o nome de usuário
    USERNAME_FIELD = "email"
    # Necessário para createsuperuser continuar funcionando
    REQUIRED_FIELDS = ["username"]