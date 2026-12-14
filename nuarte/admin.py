from django.contrib import admin

# Register your models here.
from .models import Contato, Coordenador, Evento, Grupo, Historia

admin.site.register(Contato)
admin.site.register(Coordenador)
admin.site.register(Evento)
admin.site.register(Grupo)
admin.site.register(Historia)