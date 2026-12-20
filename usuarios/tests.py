from django.contrib.auth import get_user_model
from django.test import TestCase
from usuarios.perfis import grupo_bolsistas

Usuario=get_user_model()
SENHA="Antes-depois-2026!x"

class AutenticacaoTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.usuario=Usuario.objects.create_user(username="bolsista",email="bolsa@example.test",password=SENHA)
        cls.usuario.groups.add(grupo_bolsistas())

    def test_login_valido_e_invalido(self):
        r=self.client.post("/registro/login/",{"username":self.usuario.email,"password":"errada"})
        self.assertEqual(r.status_code,200)
        self.assertNotIn("_auth_user_id",self.client.session)
        self.assertRedirects(self.client.post("/registro/login/",{"username":self.usuario.email,"password":SENHA}),"/dashboard/")

    def test_cadastro_publico_bloqueado(self):
        self.assertEqual(self.client.get("/usuarios/cadastro/").status_code,302)
        self.assertEqual(self.client.post("/usuarios/cadastro/",{"username":"intruso","email":"intruso@example.test","password1":SENHA,"password2":SENHA}).status_code,302)
        self.assertFalse(Usuario.objects.filter(email="intruso@example.test").exists())

    def test_alterar_senha(self):
        self.client.force_login(self.usuario)
        self.assertEqual(self.client.get("/registro/password_change/").status_code,200)
        nova="Senha-nova-2026!xyz"
        r=self.client.post("/registro/password_change/",{"old_password":SENHA,"new_password1":nova,"new_password2":nova})
        self.assertRedirects(r,"/registro/password_change/done/")
        self.usuario.refresh_from_db()
        self.assertTrue(self.usuario.check_password(nova))
        self.assertEqual(self.client.get("/usuarios/perfil/").status_code,200)

    def test_logout(self):
        self.client.force_login(self.usuario)
        self.assertRedirects(self.client.post("/registro/logout/"),"/")
        self.assertNotIn("_auth_user_id",self.client.session)

    def test_editar_perfil(self):
        self.client.force_login(self.usuario)
        self.assertEqual(self.client.get("/usuarios/editar-perfil/").status_code,200)
        r=self.client.post("/usuarios/editar-perfil/",{"username":"bolsista","first_name":"Teste","email":"bolsa@example.test","last_name":"Perfil"})
        self.assertRedirects(r,"/usuarios/perfil/")
        self.usuario.refresh_from_db()
        self.assertEqual(self.usuario.first_name,"Teste")