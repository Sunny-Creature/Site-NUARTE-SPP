from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods, require_GET, require_POST
from django.core.paginator import Paginator
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from nuarte.forms import FormContato
from nuarte.models import Contato, Coordenador, Evento, Grupo, Historia
from usuarios.models import Usuario
from dashboard.forms import FormCoordenador, FormEvento, FormGrupo, FormHistoria, FormUsuario
from usuarios.forms import UsuarioCreationForm
from usuarios.perfis import pode_acessar_painel, somente_administrador

def resposta_formulario(form):
    return JsonResponse({"erros": form.errors.get_json_data()}, status=400)

@login_required
@ensure_csrf_cookie
def dashboard(request):
    if not pode_acessar_painel(request.user):
        from django.core.exceptions import PermissionDenied
        raise PermissionDenied
    dados = {
        "coordenadores": Coordenador.objects.count(),
        "eventos": Evento.objects.count(),
        "grupos": Grupo.objects.count(),
        "usuarios": Usuario.objects.count() if request.user.is_superuser else None,
        "historias": Historia.objects.count(),
        "contatos": Contato.objects.count() if request.user.is_superuser else None,
    }
    return render(
        request,
        "dashboard/dashboard.html",
        {"dados": dados}
    )

# COORDENADORES
@login_required
@permission_required("nuarte.view_coordenador", raise_exception=True)
@require_http_methods(["GET"])
def listar_coordenadores(request):
    dados = [
        {"id": c.id, "nome": c.nome, "biografia": c.biografia,
         "icone": c.icone.url if c.icone else None}
        for c in Coordenador.objects.order_by("id")
    ]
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
            "icone": grupo.icone.url if grupo.icone else None,
            "imagem": grupo.imagem.url if grupo.imagem else None,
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
@somente_administrador
@permission_required("usuarios.view_usuario", raise_exception=True)
@require_http_methods(["GET"])
def listar_usuarios(request):
    usuarios = Usuario.objects.all().order_by("id")
    dados = [
        {
            "id": usuario.id,
            "username": usuario.username,
            "first_name": usuario.first_name,
            "last_name": usuario.last_name,
            "email": usuario.email,
            "is_active": usuario.is_active,
            "is_superuser": usuario.is_superuser,
            "icone_usuario": (
                usuario.icone_usuario.url
                if usuario.icone_usuario
                else None
            ),
        }
        for usuario in usuarios
    ]
    return JsonResponse({"usuarios": dados})

@login_required
@somente_administrador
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
@somente_administrador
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
@somente_administrador
@permission_required("usuarios.change_usuario", raise_exception=True)
@require_http_methods(["POST"])
def editar_usuario(request, id_usuario):
    usuario = get_object_or_404(Usuario, id=id_usuario)
    form = FormUsuario(request.POST, request.FILES, instance=usuario)
    if usuario.is_superuser:
        return JsonResponse({"erro": "Edite administradores pelo admin do Django."}, status=403)
    if form.is_valid():
        form.save()
        return JsonResponse({"mensagem": "Usuário atualizado."})
    return resposta_formulario(form)

@login_required
@somente_administrador
@permission_required("usuarios.delete_usuario", raise_exception=True)
@require_http_methods(["POST"])
def remover_usuario(request, id_usuario):
    usuario = get_object_or_404(Usuario, id=id_usuario)
    if usuario.is_superuser:
        return JsonResponse({"erro": "Não é possível excluir administradores pelo painel."}, status=403)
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
        "mensagem": "Evento removido com sucesso!"
    })

def ajax_listar_coordenadores(request):
    return listar_coordenadores(request)
def ajax_criar_coordenador(request):
    return novo_coordenador(request)
def ajax_editar_coordenador(request, id):
    return editar_coordenador(request, id)
def ajax_excluir_coordenador(request, id):
    return remover_coordenador(request, id)

def ajax_listar_grupos(request):
    return listar_grupos(request)
def ajax_criar_grupo(request):
    return novo_grupo(request)
def ajax_editar_grupo(request, id):
    return editar_grupo(request, id)
def ajax_excluir_grupo(request, id):
    return remover_grupo(request, id)

@require_GET
@login_required
@permission_required("nuarte.view_historia", raise_exception=True)
def ajax_listar_historias(request):
    historias = Historia.objects.all().order_by("id")
    dados = [
        {
            "id": historia.id,
            "resumo": historia.resumo,
            "descricao": historia.descricao,
            "imagem": historia.imagem.url if historia.imagem else None,
        }
        for historia in historias
    ]
    return JsonResponse({"historias": dados})


@require_POST
@login_required
@permission_required("nuarte.add_historia", raise_exception=True)
def ajax_criar_historia(request):
    form = FormHistoria(request.POST, request.FILES)
    if form.is_valid():
        historia = form.save()
        return JsonResponse({
            "sucesso": True,
            "mensagem": "História cadastrada com sucesso!",
            "id": historia.id,
        }, status=201)
    return resposta_formulario(form)

@require_POST
@login_required
@permission_required("nuarte.change_historia", raise_exception=True)
def ajax_editar_historia(request, id):
    historia = get_object_or_404(Historia, id=id)
    form = FormHistoria(request.POST, request.FILES, instance=historia)
    if form.is_valid():
        form.save()
        return JsonResponse({
            "sucesso": True,
            "mensagem": "História atualizada com sucesso!",
        })
    return resposta_formulario(form)


@require_POST
@login_required
@permission_required("nuarte.delete_historia", raise_exception=True)
def ajax_excluir_historia(request, id):
    historia = get_object_or_404(Historia, id=id)
    historia.delete()
    return JsonResponse({
        "sucesso": True,
        "mensagem": "História excluída com sucesso!",
    })

def ajax_listar_usuarios(request):
    return listar_usuarios(request)
def ajax_criar_usuario(request):
    return novo_usuario(request)
def ajax_editar_usuario(request, id):
    return editar_usuario(request, id_usuario=id)
def ajax_excluir_usuario(request, id):
    return remover_usuario(request, id_usuario=id)

@require_POST
def ajax_criar_contato(request):
    form = FormContato(request.POST)
    if form.is_valid():
        contato = form.save()
        return JsonResponse({
            "sucesso": True,
            "mensagem": "Mensagem enviada com sucesso!",
            "id": contato.id,
        }, status=201)
    return resposta_formulario(form)
@require_GET
@login_required
@somente_administrador
@permission_required("nuarte.view_contato", raise_exception=True)
def ajax_listar_contatos(request):
    contatos = Contato.objects.all().order_by("-data_envio", "-hora_envio")
    dados = [
        {
            "id": contato.id,
            "nome": contato.nome,
            "mensagem": contato.mensagem,
            "data_envio": contato.data_envio.isoformat(),
            "hora_envio": contato.hora_envio.isoformat(),
        }
        for contato in contatos
    ]
    return JsonResponse({"contatos": dados})