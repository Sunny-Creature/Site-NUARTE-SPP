from django import forms
from .models import Contato

class FormContato(forms.ModelForm):

    class Meta:
        model = Contato
        fields = ["nome", "mensagem"]
        widgets = {
            "nome": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Seu nome",
            }),
            "mensagem": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Digite sua mensagem",
            }),
        }

    def clean_nome(self):
        nome = self.cleaned_data["nome"].strip()
        if not nome:
            raise forms.ValidationError(
                "O nome não pode ficar vazio."
            )
        return nome

    def clean_mensagem(self):
        mensagem = self.cleaned_data["mensagem"].strip()
        if not mensagem:
            raise forms.ValidationError(
                "A mensagem não pode ficar vazia."
            )
        return mensagem