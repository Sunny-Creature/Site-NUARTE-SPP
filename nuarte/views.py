from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib import messages
from django.http import JsonResponse
import time
from django.contrib.messages import get_messages
from nuarte.models import Coordenador, Evento, Grupo, Historia
from nuarte.forms import FormContato

# Create your views here.

# - - - - PÁGINA PRINCIPAL - - - -
def index(request):
    context = {
        'grupos': Grupo.objects.all(),
        'coordenadores': Coordenador.objects.all(),
        'form_contato': FormContato(),
    }
    # - - - - FORMUÁRIO DE MENSAGEM - - - -
    if request.method == 'POST':
        form_contato = FormContato(request.POST)

        if form_contato.is_valid():
            form_contato.save()
            messages.success(request, "Mensagem enviada com sucesso!")

    return render(request, "nuarte/index.html", context)

# - - - - PÁGINA DE EVENTOS - - - -
def eventos(request, id):
    eventos = Evento.objects.filter(id=id).order_by("id")
    paginator = Paginator(eventos, 6)
    num_pagina = request.GET.get('p')
    eventos_da_pagina = paginator.get_page(num_pagina)
    return render(request, "nuarte/eventos.html", {"eventos": eventos_da_pagina})

# - - - - PÁGINA DE GRUPOS - - - -
def grupos(request):
    context = {
        'grupos': Grupo.objects.all(),
    }
    return render(request, "nuarte/grupos.html", context)

# - - - - PÁGINA DE HISTÓRIA - - - -
def historia(request):
    context = {
        'historia': Historia.objects.first(),
        'coordenadores': Coordenador.objects.all(),
    }
    return render(request, "nuarte/historia.html", context)