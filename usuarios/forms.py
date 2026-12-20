from django import forms
from django.db import transaction
from .perfis import grupo_bolsistas
from django.contrib.auth.forms import (UserCreationForm, UserChangeForm,)
from .models import Usuario

class UsuarioCreationForm(UserCreationForm):
    class Meta:
        model = Usuario
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "icone_usuario",
        ]

    def clean_email(self):
        email = self.cleaned_data["email"].lower().strip()

        if Usuario.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Este e-mail já está cadastrado."
            )
        return email


    @transaction.atomic
    def save(self, commit=True):
        usuario = super().save(commit=commit)
        if commit:
            usuario.groups.add(grupo_bolsistas())
        return usuario


class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "icone_usuario",
            "is_active",
            "groups",
        ]


class UsuarioChangeForm(UserChangeForm):
    password = None
    class Meta:
        model = Usuario
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "icone_usuario",
        ]