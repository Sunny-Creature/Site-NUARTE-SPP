from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods, require_GET, require_POST
from django.core.paginator import Paginator
from nuarte.models import Contato, Coordenador, Evento, Grupo, Historia
from usuarios.models import Usuario
from dashboard.forms import FormCoordenador, FormEvento, FormGrupo, FormHistoria, FormUsuario
from usuarios.forms import UsuarioCreationForm

def resposta_formulario(form):
    return JsonResponse({"erros": form.errors.get_json_data()}, status=400)

@login_required
def dashboard(request):
    if not request.user.is_staff:
        return JsonResponse({"erro": "Acesso restrito à equipe administrativa."}, status=403)
    dados = {
        "coordenadores": Coordenador.objects.count(),
        "eventos": Evento.objects.count(),
        "grupos": Grupo.objects.count(),
        "usuarios": Usuario.objects.count(),
        "historias": Historia.objects.count(),
    }
    return JsonResponse(dados)

# COORDENADORES
@login_required
@permission_required("nuarte.view_coordenador", raise_exception=True)
@require_http_methods(["GET"])
def listar_coordenadores(request):
    dados = list(
        Coordenador.objects.values(
            "id", "nome", "biografia"
        )
    )
    return JsonResponse({"coordenadores": dados})

@login_required
@permission_required("nuarte.add_coordenador", raise_exception=True)
@require_http_methods(["POST"])
def novo_coordenador(request):
    form = FormCoordenador(request.POST, request.FILES)
    if form.is_valid():
        coordenador = form.save()
        return JsonResponse({"mensagem": "Coordenador criado.", "id": coordenador.id}, status=201)
    return resposta_formulario(form)

@login_required
@permission_required("nuarte.view_coordenador", raise_exception=True)
@require_http_methods(["GET"])
def detalhar_coordenador(request, id):
    coordenador = get_object_or_404(Coordenador, id=id)
    return JsonResponse({
        "id": coordenador.id,
        "nome": coordenador.nome,
        "biografia": coordenador.biografia,
    })

@login_required
@permission_required("nuarte.change_coordenador", raise_exception=True)
@require_http_methods(["POST"])
def editar_coordenador(request, id):
    coordenador = get_object_or_404(Coordenador, id=id)
    form = FormCoordenador(request.POST, request.FILES,instance=coordenador)
    if form.is_valid():
        form.save()
        return JsonResponse({"mensagem": "Coordenador atualizado."})
    return resposta_formulario(form)

@login_required
@permission_required("nuarte.delete_coordenador", raise_exception=True)
@require_http_methods(["POST"])
def remover_coordenador(request, id):
    coordenador = get_object_or_404(Coordenador, id=id)
    coordenador.delete()
    return JsonResponse({"mensagem": "Coordenador removido."})

# EVENTOS
@login_required
@permission_required("nuarte.view_evento", raise_exception=True)
@require_http_methods(["GET"])
def listar_eventos(request):
    eventos = Evento.objects.all().order_by("-data", "-id")
    paginator = Paginator(eventos, 6)
    pagina = paginator.get_page(request.GET.get("p"))
    dados = [
        {
            "id": evento.id,
            "titulo": evento.titulo,
            "descricao": evento.descricao,
            "data": evento.data.isoformat() if evento.data else None,
            "link": evento.link,
        }
        for evento in pagina
    ]
    return JsonResponse({
        "eventos": dados,
        "pagina_atual": pagina.number,
        "total_paginas": paginator.num_pages,
        "total_eventos": paginator.count,
    })

@login_required
@permission_required("nuarte.add_evento", raise_exception=True)
@require_http_methods(["POST"])
def novo_evento(request):
    form = FormEvento(request.POST, request.FILES)
    if form.is_valid():
        evento = form.save()
        return JsonResponse({
            "mensagem": "Evento criado.",
            "id": evento.id,
        }, status=201)
    return resposta_formulario(form)

@login_required
@permission_required("nuarte.view_evento", raise_exception=True)
@require_http_methods(["GET"])
def detalhar_evento(request, id_evento):
    evento = get_object_or_404(Evento, id=id_evento)
    return JsonResponse({
        "id": evento.id,
        "titulo": evento.titulo,
        "descricao": evento.descricao,
        "data": evento.data.isoformat() if evento.data else None,
        "link": evento.link,
    })

@login_required
@permission_required("nuarte.change_evento", raise_exception=True)
@require_http_methods(["POST"])
def editar_evento(request, id_evento):
    evento = get_object_or_404(Evento, id=id_evento)
    form = FormEvento(
        request.POST,
        request.FILES,
        instance=evento
    )
    if form.is_valid():
        form.save()
        return JsonResponse(
            {"mensagem": "Evento atualizado."}
        )
    return resposta_formulario(form)

@login_required
@permission_required("nuarte.delete_evento", raise_exception=True)
@require_http_methods(["POST"])
def remover_evento(request, id_evento):
    evento = get_object_or_404(Evento, id=id_evento)
    evento.delete()
    return JsonResponse(
        {"mensagem": "Evento removido."}
    )

# GRUPOS
@login_required
@permission_required("nuarte.view_grupo", raise_exception=True)
@require_http_methods(["GET"])
def listar_grupos(request):
    grupos = Grupo.objects.all().order_by("id")
    dados = [
        {
            "id": grupo.id,
            "nome": grupo.nome,
            "descricao": grupo.descricao,
        }
        for grupo in grupos
    ]
    return JsonResponse({"grupos": dados})

@login_required
@permission_required("nuarte.add_grupo", raise_exception=True)
@require_http_methods(["POST"])
def novo_grupo(request):
    form = FormGrupo(request.POST, request.FILES)
    if form.is_valid():
        grupo = form.save()
        return JsonResponse({
            "mensagem": "Grupo criado.",
            "id": grupo.id,
        }, status=201)
    return resposta_formulario(form)

@login_required
@permission_required("nuarte.view_grupo", raise_exception=True)
@require_http_methods(["GET"])
def detalhar_grupo(request, id_grupo):
    grupo = get_object_or_404(Grupo, id=id_grupo)
    return JsonResponse({
        "id": grupo.id,
        "nome": grupo.nome,
        "descricao": grupo.descricao,
    })

@login_required
@permission_required("nuarte.change_grupo", raise_exception=True)
@require_http_methods(["POST"])
def editar_grupo(request, id_grupo):
    grupo = get_object_or_404(Grupo, id=id_grupo)
    form = FormGrupo(
        request.POST,
        request.FILES,
        instance=grupo
    )
    if form.is_valid():
        form.save()
        return JsonResponse(
            {"mensagem": "Grupo atualizado."}
        )
    return resposta_formulario(form)

@login_required
@permission_required("nuarte.delete_grupo", raise_exception=True)
@require_http_methods(["POST"])
def remover_grupo(request, id_grupo):
    grupo = get_object_or_404(Grupo, id=id_grupo)
    grupo.delete()
    return JsonResponse(
        {"mensagem": "Grupo removido."}
    )

# HISTÓRIA
@login_required
@permission_required("nuarte.view_historia", raise_exception=True)
@require_http_methods(["GET"])
def listar_historia(request):
    historia = Historia.objects.first()
    if historia is None:
        return JsonResponse({"mensagem": "Nenhuma história cadastrada."}, status=404)
    return JsonResponse({
        "id": historia.id,
        "resumo": historia.resumo,
        "descricao": historia.descricao,
    })

@login_required
@permission_required("nuarte.change_historia", raise_exception=True)
@require_http_methods(["POST"])
def editar_historia(request, id):
    historia = get_object_or_404(Historia, id=id)
    form = FormHistoria(
        request.POST,
        request.FILES,
        instance=historia
    )
    if form.is_valid():
        form.save()
        return JsonResponse(
            {"mensagem": "História atualizada."}
        )
    return resposta_formulario(form)

# USUÁRIOS
@login_required
@permission_required("usuarios.view_usuario", raise_exception=True)
@require_http_methods(["GET"])
def listar_usuarios(request):
    usuarios = Usuario.objects.all().order_by("id")
    dados = [
        {
            "id": usuario.id,
            "username": usuario.username,
            "nome": usuario.first_name,
            "sobrenome": usuario.last_name,
            "email": usuario.email,
            "ativo": usuario.is_active,
        }
        for usuario in usuarios
    ]
    return JsonResponse({"usuarios": dados})

@login_required
@permission_required("usuarios.add_usuario", raise_exception=True)
@require_http_methods(["POST"])
def novo_usuario(request):
    from usuarios.forms import UsuarioCreationForm
    form = UsuarioCreationForm(request.POST, request.FILES)
    if form.is_valid():
        usuario = form.save()
        return JsonResponse({"mensagem": "Usuário criado.", "id": usuario.id}, status=201)
    return resposta_formulario(form)

@login_required
@permission_required("usuarios.view_usuario", raise_exception=True)
@require_http_methods(["GET"])
def detalhar_usuario(request, id_usuario):
    usuario = get_object_or_404(Usuario, id=id_usuario)
    return JsonResponse({
        "id": usuario.id,
        "username": usuario.username,
        "nome": usuario.first_name,
        "sobrenome": usuario.last_name,
        "email": usuario.email,
        "ativo": usuario.is_active,
    })

@login_required
@permission_required("usuarios.change_usuario", raise_exception=True)
@require_http_methods(["POST"])
def editar_usuario(request, id_usuario):
    usuario = get_object_or_404(Usuario, id=id_usuario)
    form = FormUsuario(request.POST, request.FILES, instance=usuario
    )
    if form.is_valid():
        form.save()
        return JsonResponse({"mensagem": "Usuário atualizado."})
    return resposta_formulario(form)

@login_required
@permission_required("usuarios.delete_usuario", raise_exception=True)
@require_http_methods(["POST"])
def remover_usuario(request, id_usuario):
    usuario = get_object_or_404(Usuario, id=id_usuario)
    if usuario.id == request.user.id:
        return JsonResponse({"erro": "Você não pode remover sua própria conta."}, status=400)
    usuario.delete()
    return JsonResponse({"mensagem": "Usuário removido."})

# - - - - EVENTOS AJAX - - - - 
@login_required
@permission_required(
    "nuarte.view_evento",
    raise_exception=True
)
@require_GET
def listar_eventos_ajax(request):
    eventos = Evento.objects.all().order_by("-data", "-id")
    dados = [
        {
            "id": evento.id,
            "titulo": evento.titulo,
            "descricao": evento.descricao,
            "data": evento.data.isoformat() if evento.data else None,
            "link": evento.link,
            "imagem": evento.imagem.url if evento.imagem else None,
        }
        for evento in eventos
    ]
    return JsonResponse({
        "sucesso": True,
        "eventos": dados
    })

@login_required
@permission_required(
    "nuarte.add_evento",
    raise_exception=True
)
@require_POST
def criar_evento_ajax(request):
    form = FormEvento(
        request.POST,
        request.FILES
    )
    if form.is_valid():
        evento = form.save()
        return JsonResponse({
            "sucesso": True,
            "mensagem": "Evento cadastrado com sucesso!",
            "id": evento.id
        }, status=201)
    return JsonResponse({
        "sucesso": False,
        "erros": form.errors.get_json_data()
    }, status=400)

@login_required
@permission_required(
    "nuarte.change_evento",
    raise_exception=True
)
@require_POST
def editar_evento_ajax(request, id):
    evento = get_object_or_404(Evento, id=id)
    form = FormEvento(
        request.POST,
        request.FILES,
        instance=evento
    )
    if form.is_valid():
        form.save()
        return JsonResponse({
            "sucesso": True,
            "mensagem": "Evento atualizado com sucesso!"
        })
    return JsonResponse({
        "sucesso": False,
        "erros": form.errors.get_json_data()
    }, status=400)

@login_required
@permission_required(
    "nuarte.delete_evento",
    raise_exception=True
)
@require_POST
def excluir_evento_ajax(request, id):
    evento = get_object_or_404(Evento, id=id)
    evento.delete()
    return JsonResponse({
        "sucesso": True,
        "mensagem": "Evento excluído com sucesso!"
    })