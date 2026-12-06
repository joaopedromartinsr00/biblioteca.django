from django import forms
from acervo.models import Autor


# Formulário do Autor (usado para cadastro e edição)
class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nome', 'nacionalidade']
        # criacao_data e ativo não aparecem: são preenchidos automaticamente.
        labels = {
            'nome': 'Nome',
            'nacionalidade': 'Nacionalidade',
        }
