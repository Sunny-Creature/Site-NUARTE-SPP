from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth.decorators import (login_required, permission_required,)
from django.contrib.auth import get_user_model
from .forms import (UsuarioCreationForm, UsuarioChangeForm,)
from .perfis import somente_administrador

Usuario = get_user_model()

@login_required
@somente_administrador
def cadastro(request):
    if request.method == "POST":
        form = UsuarioCreationForm(
            request.POST,
            request.FILES
        )
        if form.is_valid():
            form.save()
            messages.success(request, "Cadastro realizado com sucesso!")
            return redirect("dashboard:dashboard")
    else:
        form = UsuarioCreationForm()
    return render(request, "usuarios/novo_usuario.html",
        {"form": form}
    )

@login_required
def perfil(request):
    return render(request, "registro/perfil.html",
        {"usuario": request.user}
    )

@login_required
def editar_perfil(request):
    if request.method == "POST":
        form = UsuarioChangeForm(
            request.POST,
            request.FILES,
            instance=request.user
        )
        if form.is_valid():
            form.save()
            messages.success(request, "Perfil atualizado com sucesso!")
            return redirect("usuarios:perfil")
    else:
        form = UsuarioChangeForm(instance=request.user)
    return render(
        request,
        "registro/editar_perfil.html",
        {"form": form}
    )

@login_required
@somente_administrador
@permission_required("usuarios.view_usuario", raise_exception=True)
def usuarios(request):
    lista_usuarios = Usuario.objects.all().order_by("id")
    return render(
        request,
        "usuarios/listar.html",
        {
            "usuarios": lista_usuarios,
            "titulo_pagina": "Usuários",
        }
    )