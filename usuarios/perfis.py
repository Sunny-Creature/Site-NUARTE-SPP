"""Perfis do NUARTE. is_staff reserva o acesso ao admin nativo do Django."""
from django.contrib.auth.models import Group, Permission
from django.core.exceptions import PermissionDenied
from functools import wraps

NOME_BOLSISTAS = "Bolsistas"

def grupo_bolsistas():
    grupo, _ = Group.objects.get_or_create(name=NOME_BOLSISTAS)
    recursos = ("evento", "grupo", "coordenador", "historia")
    acoes = ("view", "add", "change", "delete")
    grupo.permissions.set(Permission.objects.filter(
        content_type__app_label="nuarte",
        codename__in=[f"{acao}_{recurso}" for recurso in recursos for acao in acoes],
    ))
    return grupo

def pode_acessar_painel(usuario):
    return usuario.is_authenticated and usuario.is_active and (
        usuario.is_staff or usuario.groups.filter(name=NOME_BOLSISTAS).exists()
    )

def somente_administrador(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_superuser:
            raise PermissionDenied
        return view(request, *args, **kwargs)
    return wrapper