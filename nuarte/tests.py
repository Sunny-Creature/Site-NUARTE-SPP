from datetime import timedelta
from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from django.core.management import call_command
from .models import Grupo, Coordenador, Historia, Evento, Contato

class PaginasPublicasTests(TestCase):
    def test_paginas_vazias(self):
        for nome in ("index", "grupos", "historia", "eventos", "contatos"):
            with self.subTest(nome=nome):
                self.assertEqual(self.client.get(reverse("nuarte:"+nome)).status_code, 200)

    def test_grupos_e_coordenadores_com_e_sem_imagens(self):
        Grupo.objects.create(nome="Grupo teste", descricao="Descrição do grupo")
        Coordenador.objects.create(nome="Pessoa teste", biografia="Biografia")
        self.assertContains(self.client.get("/"), "Grupo teste")
        self.assertContains(self.client.get("/"), "Pessoa teste")
        self.assertContains(self.client.get("/grupos/"), "Descrição do grupo")
        self.assertContains(self.client.get("/historia/"), "Biografia")

    def test_historias_multiplas(self):
        for num in range(2):
            Historia.objects.create(resumo=f"História {num}", descricao="Texto")
        r = self.client.get("/historia/")
        self.assertContains(r, "História 0")
        self.assertContains(r, "História 1")

    def test_eventos_futuros_e_passados(self):
        hoje = timezone.localdate()
        Evento.objects.create(titulo="Evento futuro", descricao="Amanhã", data=hoje+timedelta(days=1))
        Evento.objects.create(titulo="Evento passado", descricao="Ontem", data=hoje-timedelta(days=1))
        r = self.client.get("/eventos/")
        self.assertContains(r,"Evento futuro")
        self.assertContains(r,"Evento passado")
        self.assertLess(r.content.index(b"Evento futuro"),r.content.index(b"Evento passado"))

    def test_contato_valido_e_redirect(self):
        r = self.client.post("/", {"nome":"Visitante teste","mensagem":"Olá"})
        self.assertRedirects(r,"/")
        self.assertEqual(Contato.objects.count(),1)
        self.client.get("/")
        self.assertEqual(Contato.objects.count(),1)

    def test_contato_invalido(self):
        self.client.post("/", {"nome":"","mensagem":""})
        self.assertEqual(Contato.objects.count(),0)

    def test_contato_ajax(self):
        r=self.client.post("/dashboard/ajax/contatos/criar/",{"nome":"Teste","mensagem":"Mensagem"})
        self.assertEqual(r.status_code,201)
        self.assertEqual(Contato.objects.count(),1)

    def test_csrf_exigido(self):
        c=Client(enforce_csrf_checks=True)
        self.assertEqual(c.post("/",{"nome":"Teste","mensagem":"Mensagem"}).status_code,403)

    def test_fixtures(self):
        call_command("loaddata","coordenadores","eventos","grupos","historia",verbosity=0)
        self.assertEqual(Coordenador.objects.count(),2)
        self.assertEqual(Evento.objects.count(),1)
        self.assertEqual(Grupo.objects.count(),1)
        self.assertEqual(Historia.objects.count(),1)
        for caminho in ("/","/eventos/","/grupos/","/historia/"):
            self.assertEqual(self.client.get(caminho).status_code,200)