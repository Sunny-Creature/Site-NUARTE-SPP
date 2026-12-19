from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib import messages
from django.http import JsonResponse
import time
from django.views.decorators.csrf import ensure_csrf_cookie
from django.contrib.messages import get_messages
from nuarte.models import Coordenador, Evento, Grupo, Historia
from nuarte.forms import FormContato

# Create your views here.

@ensure_csrf_cookie
def index(request):
    form_contato = FormContato()

    if request.method == "POST":
        form_contato = FormContato(request.POST)
        if form_contato.is_valid():
            form_contato.save()
            messages.success(request, "Mensagem enviada com sucesso!")
            form_contato = FormContato()
        else:
            messages.error(request, "Verifique os dados informados.")

    context = {
        "grupos": Grupo.objects.all(),
        "coordenadores": Coordenador.objects.all(),
        "form_contato": form_contato,
    }
    return render(request, "nuarte/index.html", context)

def eventos(request):
    lista_eventos = Evento.objects.all().order_by("-data", "-id")

    paginator = Paginator(lista_eventos, 6)
    pagina = request.GET.get("p")
    eventos_da_pagina = paginator.get_page(pagina)

    context = {
        "eventos": eventos_da_pagina,
    }
    return render(request, "nuarte/eventos.html", context)

def grupos(request):
    context = {
        "grupos": Grupo.objects.all(),
    }
    return render(request, "nuarte/grupos.html", context)

def historia(request):
    context = {
        "historia": Historia.objects.first(),
        "coordenadores": Coordenador.objects.all(),
    }
    return render(request, "nuarte/historia.html", context)