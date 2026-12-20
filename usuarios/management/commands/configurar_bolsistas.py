from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model
from usuarios.perfis import grupo_bolsistas

class Command(BaseCommand):
    help = "Configura o grupo Bolsistas; com --email, atribui o perfil a uma conta existente."

    def add_arguments(self, parser):
        parser.add_argument("--email")

    def handle(self, *args, **options):
        grupo = grupo_bolsistas()
        if options["email"]:
            try:
                usuario = get_user_model().objects.get(email__iexact=options["email"])
            except get_user_model().DoesNotExist:
                raise CommandError("E-mail não encontrado.")
            if usuario.is_superuser:
                raise CommandError("A conta já é administradora.")
            usuario.groups.add(grupo)
            self.stdout.write(self.style.SUCCESS("Perfil Bolsista atribuído."))
        else:
            self.stdout.write(self.style.SUCCESS("Grupo Bolsistas configurado."))