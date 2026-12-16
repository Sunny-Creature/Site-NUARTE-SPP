from django.contrib import admin
from .models import (Contato, Coordenador, Evento, Grupo, Historia)

@admin.register(Coordenador)
class CoordenadorAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)

@admin.register(Grupo)
class GrupoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "data")
    search_fields = ("titulo",)
    list_filter = ("data",)

@admin.register(Historia)
class HistoriaAdmin(admin.ModelAdmin):
    list_display = ("id", "resumo")

@admin.register(Contato)
class ContatoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "data_envio", "hora_envio")
    search_fields = ("nome", "mensagem")
    readonly_fields = ("data_envio", "hora_envio")