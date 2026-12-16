from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    icone_usuario = models.ImageField(upload_to="icones_usuarios/", blank=True)
    email = models.EmailField(unique=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email