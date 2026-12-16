from django import forms
from nuarte.models import (Coordenador, Evento, Grupo, Historia)
from usuarios.models import Usuario

class FormCoordenador(forms.ModelForm):
    class Meta:
        model = Coordenador
        fields = "__all__"

class FormEvento(forms.ModelForm):
    class Meta:
        model = Evento
        fields = "__all__"

class FormGrupo(forms.ModelForm):
    class Meta:
        model = Grupo
        fields = "__all__"

class FormHistoria(forms.ModelForm):
    class Meta:
        model = Historia
        fields = "__all__"

class FormUsuario(forms.ModelForm):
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