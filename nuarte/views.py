from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.contrib import messages
from django.views.decorators.csrf import ensure_csrf_cookie
from django.utils import timezone
from nuarte.models import Coordenador, Evento, Grupo, Historia
from nuarte.forms import FormContato


@ensure_csrf_cookie
def index(request):
    form_contato = FormContato()
    if request.method == "POST":
        form_contato = FormContato(request.POST)
        if form_contato.is_valid():
            form_contato.save()
            messages.success(request, "Mensagem enviada com sucesso!")
            return redirect("nuarte:index")
    return render(request, "nuarte/index.html", {
        "grupos": Grupo.objects.order_by("id"),
        "coordenadores": Coordenador.objects.order_by("id"),
        "form_contato": form_contato,
    })


def eventos(request):
    hoje = timezone.localdate()
    futuros = Evento.objects.filter(data__gte=hoje).order_by("data", "id")
    passados = Evento.objects.filter(data__lt=hoje).order_by("-data", "-id")
    return render(request, "nuarte/eventos.html", {
        "futuros": Paginator(futuros, 6).get_page(request.GET.get("futuros")),
        "passados": Paginator(passados, 6).get_page(request.GET.get("passados")),
        "sem_data": Evento.objects.filter(data__isnull=True).order_by("id"),
    })


def grupos(request):
    return render(request, "nuarte/grupos.html", {"grupos": Grupo.objects.order_by("id")})


def historia(request):
    return render(request, "nuarte/historia.html", {
        "historias": Historia.objects.order_by("id"),
        "coordenadores": Coordenador.objects.order_by("id"),
    })