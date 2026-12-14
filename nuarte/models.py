from django.db import models

# Create your models here.

class Coordenador(models.Model):
    nome_coordenador = models.CharField(max_length=100)
    bio_coordenador = models.CharField(max_length=200)
    icone_coordenador = models.ImageField(upload_to="icones_coordenadores/")

class Grupo(models.Model):
    nome_grupo = models.CharField(max_length=30)
    icone_grupo = models.ImageField(upload_to="icones_grupos/")
    desc_grupo = models.TextField()

class Evento(models.Model):
    titulo_evento = models.CharField(max_length=60)
    img_evento = models.ImageField(upload_to="img_eventos/")
    desc_evento = models.TextField()
    data_evento = models.DateField(null=True)
    link_evento = models.URLField(null=True) 

class Historia(models.Model):
    img_historia = models.ImageField(upload_to="img_historia/", blank=True)
    desc_historia = models.TextField()

# - - - - Model para formulário de mensagens anônimas - - - -
class Contato(models.Model):
    nome_contato = models.CharField(max_length=100)
    mensagem_contato = models.TextField()
    data_envio_contato = models.DateField(auto_now_add=True)
    hora_envio_contato = models.TimeField(auto_now_add=True)