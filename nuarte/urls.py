from django.urls import path
from . import views

app_name = "nuarte"

urlpatterns = [
    path("", views.index, name="index"),
    path("contato/", views.index, name="contato"),
    path("contatos/", views.index, name="contatos"),
    path("eventos/", views.eventos, name="eventos"),
    path("grupos/", views.grupos, name="grupos"),
    path("historia/", views.historia, name="historia"),
]