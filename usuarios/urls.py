from django.urls import path
from . import views

app_name = "usuarios"

urlpatterns = [
    path("", views.usuarios, name="usuarios"),

    path("cadastro/", views.cadastro, name="cadastro"),

    path("perfil/", views.perfil, name="perfil"),

    path("editar-perfil/", views.editar_perfil, name="editar-perfil"),
]