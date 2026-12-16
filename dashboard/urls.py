from django.urls import path
from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    # COORDENADORES
    path(
        "coordenadores/",
        views.listar_coordenadores,
        name="coordenadores"
    ),
    path(
        "coordenadores/novo/",
        views.novo_coordenador,
        name="novo-coordenador"
    ),
    path(
        "coordenadores/<int:id>/",
        views.detalhar_coordenador,
        name="detalhar-coordenador"
    ),
    path(
        "coordenadores/<int:id>/editar/",
        views.editar_coordenador,
        name="editar-coordenador"
    ),
    path(
        "coordenadores/<int:id>/remover/",
        views.remover_coordenador,
        name="remover-coordenador"
    ),

    # EVENTOS
    path(
        "eventos/",
        views.listar_eventos,
        name="eventos"
    ),
    path(
        "eventos/novo/",
        views.novo_evento,
        name="novo-evento"
    ),
    path(
        "eventos/<int:id_evento>/",
        views.detalhar_evento,
        name="detalhar-evento"
    ),
    path(
        "eventos/<int:id_evento>/editar/",
        views.editar_evento,
        name="editar-evento"
    ),
    path(
        "eventos/<int:id_evento>/remover/",
        views.remover_evento,
        name="remover-evento"
    ),

    # GRUPOS
    path(
        "grupos/",
        views.listar_grupos,
        name="grupos"
    ),
    path(
        "grupos/novo/",
        views.novo_grupo,
        name="novo-grupo"
    ),
    path(
        "grupos/<int:id_grupo>/",
        views.detalhar_grupo,
        name="detalhar-grupo"
    ),
    path(
        "grupos/<int:id_grupo>/editar/",
        views.editar_grupo,
        name="editar-grupo"
    ),
    path(
        "grupos/<int:id_grupo>/remover/",
        views.remover_grupo,
        name="remover-grupo"
    ),

    # HISTÓRIA
    path(
        "historia/",
        views.listar_historia,
        name="historia"
    ),
    path(
        "historia/<int:id>/editar/",
        views.editar_historia,
        name="editar-historia"
    ),

    # USUÁRIOS
    path(
        "usuarios/",
        views.listar_usuarios,
        name="usuarios"
    ),
    path(
        "usuarios/novo/",
        views.novo_usuario,
        name="novo-usuario"
    ),
    path(
        "usuarios/<int:id_usuario>/",
        views.detalhar_usuario,
        name="detalhar-usuario"
    ),
    path(
        "usuarios/<int:id_usuario>/editar/",
        views.editar_usuario,
        name="editar-usuario"
    ),
    path(
        "usuarios/<int:id_usuario>/remover/",
        views.remover_usuario,
        name="remover-usuario"
    ),
]