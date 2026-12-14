from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import permission_required, login_required
from django.http import JsonResponse
from django.contrib import messages
from django.core.paginator import Paginator
from nuarte.models import Coordenador, Grupo, Evento, Historia
from usuarios.models import Usuario
from nuarte.forms import FormContato, FormCoordenador, FormEvento, FormGrupo, FormHistoria
from usuarios.forms import UsuarioChangeForm, UsuarioCreationForm

@login_required
def dashboard(request):
    context = {
        "bolsista": Usuario.objects.first(),
    }
    if not request.user.has_perm("usuarios.adicionar_usuario"):
        return redirect("index")
    return render(request, "dashboard.html", context)

# - - - - FORMULÁRIO DE MENSAGENS (presente na página principal do site) - - - -
@login_required
@permission_required("nuarte.coordenador", raise_exception=True)
def listar_coordenadores(request):
    ordem_coordenadores = request.GET.get("ordem_coordenadores")
    if ordem_coordenadores:
        coordenadores = Coordenador.objects.all().order_by(ordem_coordenadores)
    else:
        coordenadores = Coordenador.objects.all().order_by("id")

    paginator = Paginator(coordenadores, 6)
    num_pagina = request.GET.get('p')
    coordenadores_da_pagina = paginator.get_page(num_pagina)
    return render(request, {"coordenadores": coordenadores_da_pagina})

# - - - - COORDENADORES (presente na página principal e história do núcleo) - - - -
@login_required
@permission_required("nuarte.coordenador", raise_exception=True)
def listar_coordenadores(request):
    ordem_coordenadores = request.GET.get("ordem_coordenadores")
    if ordem_coordenadores:
        coordenadores = Coordenador.objects.all().order_by(ordem_coordenadores)
    else:
        coordenadores = Coordenador.objects.all().order_by("id")

    paginator = Paginator(coordenadores, 6)
    num_pagina = request.GET.get('p')
    coordenadores_da_pagina = paginator.get_page(num_pagina)
    return render(request, {"coordenadores": coordenadores_da_pagina})

@login_required
@permission_required("nuarte.add_coordenador", raise_exception=True)
def novo_coordenador(request):
    if request.method == "POST":
        form = FormCoordenador(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Coordenador criado")
            return JsonResponse({"mensagem": "Coordenador criado"}, status=201)
        else:
            messages.error(request, "Ocorreu um problema ao criar o coordenador")
    else:
        form = FormCoordenador()
    return render(request, "dashboard/partials/_form_coordenador.html", {"form": form})

@login_required
@permission_required("nuarte.view_coordenador", raise_exception=True)
def detalhar_coordenador(request, id):
    coordenador = get_object_or_404(Coordenador, id=id)
    return render(request, "dashboard/partials/_detalhar_coordenador.html", {"coordenador": coordenador})

@login_required
@permission_required("nuarte.edit_coordenador", raise_exception=True)
def editar_coordenador(request, id):
    coordenador = get_object_or_404(Coordenador, id=id)
    if request.method == "POST":
        form = FormCoordenador(request.POST, request.FILES, instance=coordenador)
        if form.is_valid():
            form.save()
            messages.success(request, "Coordenador atualizado")
            return JsonResponse({"mensagem": "Coordenador atualizado"}, status=200)
        else:
            messages.error(request, "Ocorreu um erro ao atualizar coordenador")
    else:
        form = FormCoordenador(instance=coordenador)
    return render(request, "dashboard/partials/_form_coordenador.html", {"form": form})

@login_required
@permission_required("nuarte.delete_coordenador", raise_exception=True)
def remover_coordenador(request, id):
    coordenador = get_object_or_404(Coordenador, id=id)
    if request.method == "POST":
        coordenador.delete()
        messages.success(request, "Coordenador removido")
        return redirect("dashboard:coordenadores")
    else:
        return render(request, "dashboard/partials/_remover_coordenador.html")

# - - - - EVENTOS - - - -
@login_required
@permission_required("nuarte.add_evento", raise_exception=True)
def listar_eventos(request):
    ordem_eventos = request.GET.get("ordem_eventos")
    if ordem_eventos:
        eventos = Evento.objects.all().order_by(ordem_eventos)
    else:
        eventos = Evento.objects.all().order_by("id")

    paginator = Paginator(eventos, 6)
    num_pagina = request.GET.get('p')
    eventos_da_pagina = paginator.get_page(num_pagina)
    return render(request, "dashboard/eventos.html", {"eventos": eventos_da_pagina})

@login_required
@permission_required("nuarte.add_evento", raise_exception=True)
def novo_evento(request):
    if request.method == "POST":
        form = FormEvento(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Evento criado")
            return JsonResponse({"mensagem": "Evento criado"}, status=201)
        else:
            messages.error(request, "Ocorreu um problema ao criar o evento")
    else:
        form = FormEvento()
    return render(request, "dashboard/partials/_form_evento.html", {"form": form})

@login_required
@permission_required("nuarte.view_evento", raise_exception=True)
def detalhar_grupo(request, id):
    evento = get_object_or_404(Evento, id=id)
    return render(request, "dashboard/partials/_detalhar_evento.html", {"evento": evento})

@login_required
@permission_required("nuarte.edit_evento", raise_exception=True)
def editar_evento(request, id):
    evento = get_object_or_404(Evento, id=id)
    if request.method == "POST":
        form = FormEvento(request.POST, request.FILES, instance=evento)
        if form.is_valid():
            form.save()
            messages.success(request, "Evento atualizado")
            return JsonResponse({"mensagem": "Evento atualizado"}, status=200)
        else:
            messages.error(request, "Ocorreu um erro ao atualizar as informações do evento")
    else:
        form = FormEvento(instance=evento)
    return render(request, "dashboard/partials/_form_evento.html", {"form": form})

@login_required
@permission_required("nuarte.delete_evento", raise_exception=True)
def remover_evento(request, id):
    evento = get_object_or_404(Evento, id=id)
    if request.method == "POST":
        evento.delete()
        messages.success(request, "Evento removido")
        return redirect("dashboard:eventos")
    else:
        return render(request, "dashboard/partials/_remover_evento.html")

# - - - - GRUPOS - - - -
@login_required
@permission_required("nuarte.add_grupo", raise_exception=True)
def listar_grupos(request):
    ordem_grupos = request.GET.get("ordem_grupos")
    if ordem_grupos:
        grupos = Grupo.objects.all().order_by(ordem_grupos)
    else:
        grupos = Grupo.objects.all().order_by("id")

    paginator = Paginator(grupos, 4)
    num_pagina = request.GET.get('p')
    grupos_da_pagina = paginator.get_page(num_pagina)
    return render(request, "dashboard/grupos.html", {"grupos": grupos_da_pagina})

@login_required
@permission_required("nuarte.add_grupo", raise_exception=True)
def novo_grupo(request):
    if request.method == "POST":
        form = FormGrupo(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Grupo criado")
            return JsonResponse({"mensagem": "Grupo criado"}, status=201)
        else:
            messages.error(request, "Ocorreu um problema ao criar o grupo")
    else:
        form = FormGrupo()
    return render(request, "dashboard/partials/_form_grupo.html", {"form": form})

@login_required
@permission_required("nuarte.view_grupo", raise_exception=True)
def detalhar_grupo(request, id):
    grupo = get_object_or_404(Grupo, id=id)
    return render(request, "dashboard/partials/_detalhar_grupo.html", {"grupo": grupo})

@login_required
@permission_required("nuarte.edit_grupo", raise_exception=True)
def editar_grupo(request, id):
    grupo = get_object_or_404(Grupo, id=id)
    if request.method == "POST":
        form = FormGrupo(request.POST, request.FILES, instance=grupo)
        if form.is_valid():
            form.save()
            messages.success(request, "Grupo atualizado")
            return JsonResponse({"mensagem": "Grupo atualizado"}, status=200)
        else:
            messages.error(request, "Ocorreu um erro ao atualizar o grupo")
    else:
        form = FormGrupo(instance=grupo)
    return render(request, "dashboard/partials/_form_grupo.html", {"form": form})

@login_required
@permission_required("nuarte.delete_grupo", raise_exception=True)
def remover_grupo(request, id):
    grupo = get_object_or_404(Grupo, id=id)
    if request.method == "POST":
        grupo.delete()
        messages.success(request, "Grupo removido")
        return redirect("dashboard:grupos")
    else:
        return render(request, "dashboard/partials/_remover_grupo.html")


# - - - - HISTÓRIA - - - -
@login_required
@permission_required("nuarte.edit_historia", raise_exception=True)
def editar_historia(request, id):
    historia = get_object_or_404(Historia, id=id)
    if request.method == "POST":
        form = FormHistoria(request.POST, request.FILES, instance=historia)
        if form.is_valid():
            form.save()
            messages.success(request, "História atualizada")
            return JsonResponse({"mensagem": "História atualizada"}, status=200)
        else:
            messages.error(request, "Ocorreu um erro ao atualizar história")
    else:
        form = FormHistoria(instance=historia)
    return render(request, "dashboard/partials/_form_historia.html", {"form": form})

# - - - - USUÁRIOS/BOLSISTAS - - - -
@login_required
def listar_usuarios(request):
    ordem_users = request.GET.get("ordem_users")
    if ordem_users:
        usuarios = Usuario.objects.all().order_by(ordem_users)
    else:
        usuarios = Usuario.objects.all().order_by("id")
    paginator = Paginator(usuarios, 5)
    num_pagina = request.GET.get('p')
    users_da_pagina = paginator.get_page(num_pagina)
    return render(request, "dashboard/usuarios.html", {"usuarios": users_da_pagina})

@login_required
@permission_required("nuarte.add_usuario", raise_exception=True)
def novo_usuario(request):
    if request.method == "POST":
        form = UsuarioCreationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Usuário criado")
            return redirect("dashboard:usuarios")
        else:
            messages.error(request, "Erro ao criar usuário")
    else:
        form = UsuarioCreationForm()
    return render(request, "dashboard/novo_usuario.html", {"form": form})

@login_required
def detalhar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    return render(request, "dashboard/detalhar_usuario.html", {"usuario": usuario})

@login_required
def editar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    if request.method == "POST":
        form = UsuarioChangeForm(request.POST, request.FILES, instance=usuario)
        if form.is_valid():
            form.save()
            messages.success(request, "Usuário atualizado")
            return redirect("dashboard:usuarios")
        else:
            messages.error(request, "Erro ao editar o usuário")
    else:
        form = UsuarioChangeForm(instance=usuario)
    return render(request, "dashboard/editar_usuario.html", {"form": form})

@login_required
@permission_required("nuarte.delete_usuario", raise_exception=True)
def remover_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    if request.method == "POST":
        if usuario.id == request.user.id:
            messages.error(request, "Não foi possível remover o usuário")
        else:
            usuario.delete()
            messages.success(request, "Usuário removido")
        return redirect("dashboard:usuarios")
    else:
        return render(request, "dashboard/remover_usuario.html")