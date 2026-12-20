from datetime import date
from io import BytesIO
from tempfile import TemporaryDirectory
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from nuarte.models import Evento, Grupo, Coordenador, Historia
from usuarios.perfis import grupo_bolsistas
from PIL import Image

Usuario = get_user_model()
SENHA = "Teste-Nuarte-2026!x"

class PainelTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.adm = Usuario.objects.create_superuser(email="adm@example.test",username="adm",password=SENHA)
        cls.bolsista = Usuario.objects.create_user(email="bolsista@example.test",username="bolsa",password=SENHA)
        cls.bolsista.groups.add(grupo_bolsistas())
        cls.comum = Usuario.objects.create_user(email="comum@example.test",username="comum",password=SENHA)

    def test_visitante_bloqueado(self):
        self.assertEqual(self.client.get("/dashboard/").status_code,302)
        self.assertEqual(self.client.get("/dashboard/ajax/contatos/").status_code,302)
        self.assertEqual(self.client.post("/dashboard/ajax/eventos/criar/",{}).status_code,302)

    def test_admin_dashboard_e_listas(self):
        self.client.force_login(self.adm)
        self.assertContains(self.client.get("/dashboard/"), "Contatos recebidos")
        for recurso in ("eventos","grupos","historias","coordenadores","usuarios","contatos"):
            self.assertEqual(self.client.get(f"/dashboard/ajax/{recurso}/").status_code,200)

    def test_bolsista_dashboard_e_restricoes(self):
        self.client.force_login(self.bolsista)
        r=self.client.get("/dashboard/")
        self.assertContains(r,"Equipe NUARTE")
        self.assertNotContains(r,'value="usuarios"')
        self.assertNotContains(r,'value="contatos"')
        for recurso in ("eventos","grupos","historias","coordenadores"):
            self.assertEqual(self.client.get(f"/dashboard/ajax/{recurso}/").status_code,200)
        for recurso in ("usuarios","contatos"):
            self.assertEqual(self.client.get(f"/dashboard/ajax/{recurso}/").status_code,403)
        self.assertEqual(self.client.post("/dashboard/ajax/usuarios/criar/",{}).status_code,403)
        self.assertEqual(self.client.get("/usuarios/cadastro/").status_code,403)

    def test_usuario_comum_sem_permissoes(self):
        self.client.force_login(self.comum)
        self.assertEqual(self.client.get("/dashboard/").status_code,403)
        self.assertEqual(self.client.get("/dashboard/ajax/grupos/").status_code,403)

    def test_crud_modulos_por_bolsista(self):
        self.client.force_login(self.bolsista)
        exemplos = [
          ("eventos", Evento, {"titulo":"Evento teste","descricao":"Texto","data":"2026-12-20","link":""}, "titulo"),
          ("grupos", Grupo, {"nome":"Grupo teste","descricao":"Texto"}, "nome"),
          ("coordenadores", Coordenador, {"nome":"Coordenação teste","biografia":"Texto"}, "nome"),
          ("historias", Historia, {"resumo":"História teste","descricao":"Texto"}, "resumo"),
        ]
        for recurso, modelo, payload, campo in exemplos:
            with self.subTest(recurso=recurso):
                base=f"/dashboard/ajax/{recurso}/"
                r=self.client.post(base+"criar/",payload)
                self.assertEqual(r.status_code,201,r.content)
                pk=r.json()["id"]
                self.assertTrue(modelo.objects.filter(pk=pk).exists())
                payload[campo]="Editado"
                self.assertEqual(self.client.post(base+f"{pk}/editar/",payload).status_code,200)
                self.assertEqual(getattr(modelo.objects.get(pk=pk),campo),"Editado")
                self.assertEqual(self.client.post(base+f"{pk}/excluir/").status_code,200)
                self.assertFalse(modelo.objects.filter(pk=pk).exists())

    def test_upload_e_publicacao(self):
        self.client.force_login(self.bolsista)
        with TemporaryDirectory() as tmp, override_settings(MEDIA_ROOT=tmp):
            fp=BytesIO()
            Image.new("RGB",(12,12),"blue").save(fp,"PNG")
            arquivo=SimpleUploadedFile("teste.png",fp.getvalue(),content_type="image/png")
            r=self.client.post("/dashboard/ajax/grupos/criar/",{"nome":"Grupo imagem","descricao":"Texto","imagem":arquivo})
            self.assertEqual(r.status_code,201)
            g=Grupo.objects.get(pk=r.json()["id"])
            self.assertContains(self.client.get("/grupos/"),g.imagem.url)

    def test_cadastro_bolsista_por_admin(self):
        self.client.force_login(self.adm)
        r=self.client.post("/dashboard/ajax/usuarios/criar/",{"username":"novo","email":"novo@example.test","password1":SENHA,"password2":SENHA})
        self.assertEqual(r.status_code,201,r.content)
        novo=Usuario.objects.get(email="novo@example.test")
        self.assertTrue(novo.check_password(SENHA))
        self.assertTrue(novo.groups.filter(name="Bolsistas").exists())
        self.assertFalse(novo.is_staff)
        self.assertFalse(novo.is_superuser)
        self.client.logout()
        self.assertRedirects(self.client.post("/registro/login/",{"username":novo.email,"password":SENHA}),"/dashboard/")

    def test_admin_protegido(self):
        self.client.force_login(self.adm)
        self.assertEqual(self.client.post(f"/dashboard/ajax/usuarios/{self.adm.pk}/excluir/").status_code,403)
        self.assertEqual(self.client.post(f"/dashboard/ajax/usuarios/{self.adm.pk}/editar/",{}).status_code,403)

    def test_editar_e_excluir_bolsista(self):
        self.client.force_login(self.adm)
        r=self.client.post(f"/dashboard/ajax/usuarios/{self.bolsista.pk}/editar/",{"username":"bolsa","email":"bolsista@example.test","first_name":"Nome atualizado","is_active":"on"})
        self.assertEqual(r.status_code,200,r.content)
        self.bolsista.refresh_from_db()
        self.assertEqual(self.bolsista.first_name,"Nome atualizado")
        self.assertEqual(self.client.post(f"/dashboard/ajax/usuarios/{self.bolsista.pk}/excluir/").status_code,200)
        self.assertFalse(Usuario.objects.filter(pk=self.bolsista.pk).exists())

    def test_formulario_admin_cadastro(self):
        self.client.force_login(self.adm)
        self.assertEqual(self.client.get("/usuarios/cadastro/").status_code,200)
        self.assertEqual(self.client.get("/usuarios/").status_code,200)

    def test_metodo_invalido(self):
        self.client.force_login(self.adm)
        self.assertEqual(self.client.get("/dashboard/ajax/eventos/criar/").status_code,405)