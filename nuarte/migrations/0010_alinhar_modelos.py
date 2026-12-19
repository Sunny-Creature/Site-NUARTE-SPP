from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ("nuarte", "0009_rename_horas_envio_contato_contato_hora_envio_contato_and_more"),
    ]

    operations = [
        # Ajusta os nomes dos modelos
        migrations.RenameModel(
            old_name="Grupos",
            new_name="Grupo",
        ),
        migrations.RenameModel(
            old_name="Coordenadores",
            new_name="Coordenador",
        ),
        migrations.RenameModel(
            old_name="Eventos",
            new_name="Evento",
        ),

        # Ajusta os campos de Grupo
        migrations.RenameField(
            model_name="grupo",
            old_name="nome_grupo",
            new_name="nome",
        ),
        migrations.RenameField(
            model_name="grupo",
            old_name="icone_grupo",
            new_name="icone",
        ),
        migrations.RenameField(
            model_name="grupo",
            old_name="desc_grupo",
            new_name="descricao",
        ),
        migrations.RemoveField(
            model_name="grupo",
            name="nome_bolsista",
        ),
        migrations.RemoveField(
            model_name="grupo",
            name="icone_bolsista",
        ),
        migrations.AddField(
            model_name="grupo",
            name="imagem",
            field=models.ImageField(
                upload_to="img_grupos/",
                blank=True,
                default="",
            ),
            preserve_default=False,
        ),

        # Ajusta os campos de Coordenador
        migrations.RenameField(
            model_name="coordenador",
            old_name="nome_coordenador",
            new_name="nome",
        ),
        migrations.RenameField(
            model_name="coordenador",
            old_name="bio_coordenador",
            new_name="biografia",
        ),
        migrations.RenameField(
            model_name="coordenador",
            old_name="icone_coordenador",
            new_name="icone",
        ),

        # Ajusta os campos de Evento
        migrations.RenameField(
            model_name="evento",
            old_name="titulo_evento",
            new_name="titulo",
        ),
        migrations.RenameField(
            model_name="evento",
            old_name="desc_evento",
            new_name="descricao",
        ),
        migrations.RenameField(
            model_name="evento",
            old_name="img_evento",
            new_name="imagem",
        ),
        migrations.RenameField(
            model_name="evento",
            old_name="data_evento",
            new_name="data",
        ),
        migrations.RenameField(
            model_name="evento",
            old_name="link_evento",
            new_name="link",
        ),

        # Ajusta os campos de História
        migrations.RenameField(
            model_name="historia",
            old_name="img_historia",
            new_name="imagem",
        ),
        migrations.RenameField(
            model_name="historia",
            old_name="desc_historia",
            new_name="descricao",
        ),
        migrations.AddField(
            model_name="historia",
            name="resumo",
            field=models.CharField(
                max_length=200,
                default="",
            ),
            preserve_default=False,
        ),

        # Ajusta os campos de Contato
        migrations.RenameField(
            model_name="contato",
            old_name="nome_contato",
            new_name="nome",
        ),
        migrations.RenameField(
            model_name="contato",
            old_name="mensagem_contato",
            new_name="mensagem",
        ),
        migrations.RenameField(
            model_name="contato",
            old_name="data_envio_contato",
            new_name="data_envio",
        ),
        migrations.RenameField(
            model_name="contato",
            old_name="hora_envio_contato",
            new_name="hora_envio",
        ),
    ]