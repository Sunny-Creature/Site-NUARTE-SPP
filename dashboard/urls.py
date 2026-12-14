from django.urls import path
from . import views

app_name = "dashboard"

urlpatterns = [
    path('', views.dashboard, name="dashboard"),

    # - - - - EVENTOS - - - -
    path('eventos/', views.listar_eventos, name="eventos"),
    path('eventos/novo_evento', views.novo_evento, name="novo-evento"),
    path('eventos/<int:id_evento>/detalhar_evento', views.detalhar_evento, name="detalhar-evento"),
    path('eventos/<int:id_evento>/editar_evento', views.editar_evento, name="editar-evento"),
    path('eventos/<int:id_evento>/remover_evento/', views.remover_evento, name="remover-evento"),

    # - - - - GRUPOS - - - -
    path('grupos/', views.listar_grupos, name="grupos"),
    path('grupos/novo_grupo', views.novo_grupo, name="novo-grupo"),
    path('grupos/<int:id_grupo>/detalhar_grupo', views.detalhar_grupo, name="detalhar-grupo"),
    path('grupos/<int:id_grupo>/editar_grupo', views.editar_grupo, name="editar-grupo"),
    path('grupos/<int:id_grupo>/remover_grupo/', views.remover_grupo, name="remover-grupo"),

    # - - - - HISTÓRIA - - - -
    path('historia/editar_historia', views.historia, name="editar-historia"),

    # - - - - USUÁRIOS/BOLSISTAS - - - -
    path('usuarios/', views.listar_usuarios, name="usuarios"),
    path('usuarios/novo_usuario', views.novo_usuario, name="novo-usuario"),
    path('usuarios/<int:id_usuario>/detalhar_usuario', views.detalhar_usuario, name="detalhar-usuario"),
    path('usuarios/<int:id_usuario>/editar_usuario', views.editar_usuario, name="editar-usuario"),
    path('usuarios/<int:id_usuario>/remover_usuario/', views.remover_usuario, name="remover-usuario"),
]