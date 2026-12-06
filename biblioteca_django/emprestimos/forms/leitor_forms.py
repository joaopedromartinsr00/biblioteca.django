from django import forms
from emprestimos.models import Leitor

# Checagem de e-mail -> O EmailField do model já valida se é e-mail válido e único.


# Formulário do Leitor (usado para cadastro e edição)
class LeitorForm(forms.ModelForm):
    class Meta:
        model = Leitor
        fields = ['nome', 'email', 'telefone']
        labels = {
            'nome': 'Nome',
            'email': 'E-mail',
            'telefone': 'Telefone',
        }
