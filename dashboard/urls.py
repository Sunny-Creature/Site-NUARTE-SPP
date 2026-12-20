from django.urls import path
from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    # - - - - COORDENADORES - - - -
    path("coordenadores/", views.listar_coordenadores, name="coordenadores"),
    path("coordenadores/novo/", views.novo_coordenador, name="novo-coordenador"),
    path("coordenadores/<int:id>/", views.detalhar_coordenador, name="detalhar-coordenador"),
    path("coordenadores/<int:id>/editar/", views.editar_coordenador, name="editar-coordenador"),
    path("coordenadores/<int:id>/remover/", views.remover_coordenador, name="remover-coordenador"),

    # - - - - EVENTOS - - - -
    path("eventos/", views.listar_eventos, name="eventos"),
    path("eventos/novo/", views.novo_evento, name="novo-evento"),
    path("eventos/<int:id_evento>/", views.detalhar_evento, name="detalhar-evento"),
    path("eventos/<int:id_evento>/editar/", views.editar_evento, name="editar-evento"),
    path("eventos/<int:id_evento>/remover/", views.remover_evento, name="remover-evento"),

    # - - - - GRUPOS - - - -
    path("grupos/", views.listar_grupos, name="grupos"),
    path("grupos/novo/", views.novo_grupo, name="novo-grupo"),
    path("grupos/<int:id_grupo>/", views.detalhar_grupo, name="detalhar-grupo"),
    path("grupos/<int:id_grupo>/editar/", views.editar_grupo, name="editar-grupo"),
    path("grupos/<int:id_grupo>/remover/", views.remover_grupo, name="remover-grupo"),

    # - - - - HISTÓRIA - - - -
    path("historia/", views.listar_historia, name="historia"),
    path("historia/<int:id>/editar/", views.editar_historia, name="editar-historia"),

    # - - - - USUÁRIOS - - - -
    path("usuarios/", views.listar_usuarios, name="usuarios"),
    path("usuarios/novo/", views.novo_usuario, name="novo-usuario"),
    path("usuarios/<int:id_usuario>/", views.detalhar_usuario, name="detalhar-usuario"),
    path("usuarios/<int:id_usuario>/editar/", views.editar_usuario, name="editar-usuario"),
    path("usuarios/<int:id_usuario>/remover/", views.remover_usuario, name="remover-usuario"),

    # - - - - ROTAS AJAX - - - -
    path("ajax/eventos/", views.listar_eventos_ajax, name="ajax-listar-eventos"),
    path("ajax/eventos/criar/", views.criar_evento_ajax, name="ajax-criar-evento"),
    path("ajax/eventos/<int:id>/editar/", views.editar_evento_ajax, name="ajax-editar-evento"),
    path("ajax/eventos/<int:id>/excluir/", views.excluir_evento_ajax, name="ajax-excluir-evento"),

    path('ajax/coordenadores/', views.ajax_listar_coordenadores, name='ajax-listar-coordenadores'),
    path('ajax/coordenadores/criar/', views.ajax_criar_coordenador, name='ajax-criar-coordenador'),
    path('ajax/coordenadores/<int:id>/editar/', views.ajax_editar_coordenador, name='ajax-editar-coordenador'),
    path('ajax/coordenadores/<int:id>/excluir/', views.ajax_excluir_coordenador, name='ajax-excluir-coordenador'),

    path('ajax/grupos/', views.ajax_listar_grupos, name='ajax-listar-grupos'),
    path('ajax/grupos/criar/', views.ajax_criar_grupo, name='ajax-criar-grupo'),
    path('ajax/grupos/<int:id>/editar/', views.ajax_editar_grupo, name='ajax-editar-grupo'),
    path('ajax/grupos/<int:id>/excluir/', views.ajax_excluir_grupo, name='ajax-excluir-grupo'),

    path('ajax/historias/', views.ajax_listar_historias, name='ajax-listar-historias'),
    path('ajax/historias/criar/', views.ajax_criar_historia, name='ajax-criar-historia'),
    path('ajax/historias/<int:id>/editar/', views.ajax_editar_historia, name='ajax-editar-historia'),
    path('ajax/historias/<int:id>/excluir/', views.ajax_excluir_historia, name='ajax-excluir-historia'),

    path('ajax/usuarios/', views.ajax_listar_usuarios, name='ajax-listar-usuarios'),
    path('ajax/usuarios/criar/', views.ajax_criar_usuario, name='ajax-criar-usuario'),
    path('ajax/usuarios/<int:id>/editar/', views.ajax_editar_usuario, name='ajax-editar-usuario'),
    path('ajax/usuarios/<int:id>/excluir/', views.ajax_excluir_usuario, name='ajax-excluir-usuario'),

    path('ajax/contatos/', views.ajax_listar_contatos, name='ajax-listar-contatos'),
    path('ajax/contatos/criar/', views.ajax_criar_contato, name='ajax-criar-contato'),
]