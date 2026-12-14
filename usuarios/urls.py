from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = "usuarios"
urlpatterns = [
    path('', views.usuarios, name="usuarios"),
    path('register/', views.cadastro, name="cadastro"),
    path('novo_usuario/', views.novo_usuario, name="novo-usuario"),
    path('perfil/', views.perfil, name="perfil"),
    path('editar_perfil/', views.editar_perfil, name="editar-perfil"),
    path(
        'login/', 
        auth_views.LoginView.as_view(
            redirect_authenticated_user=True
        ),
        name='login'
    ),
    path("", include("django.contrib.auth.urls")),
]