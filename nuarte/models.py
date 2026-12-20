from django.db import models

# Create your models here.

class Coordenador(models.Model):
    nome = models.CharField(max_length=100)
    biografia = models.CharField(max_length=200)
    icone = models.ImageField(upload_to="icones_coordenadores/", blank=True)

class Grupo(models.Model):
    nome = models.CharField(max_length=30)
    descricao = models.TextField()
    icone = models.ImageField(upload_to="icones_grupos/", blank=True)
    imagem = models.ImageField(upload_to="img_grupos/", blank=True)

class Evento(models.Model):
    titulo = models.CharField(max_length=60)
    descricao = models.TextField()
    imagem = models.ImageField(upload_to="img_eventos/", blank=True)
    data = models.DateField(null=True)
    link = models.URLField(null=True, blank=True) 

class Historia(models.Model):
    imagem = models.ImageField(upload_to="img_historia/", blank=True)
    resumo = models.CharField(max_length=200)
    descricao = models.TextField()

# - - - - Model para formulário de mensagens anônimas - - - -
class Contato(models.Model):
    nome = models.CharField(max_length=100)
    mensagem = models.TextField()
    data_envio = models.DateField(auto_now_add=True)
    hora_envio = models.TimeField(auto_now_add=True)