from django import forms
from acervo.models import Autor, Livro


# Formulário do Livro (usado para cadastro e edição)
class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = ['titulo', 'autor', 'isbn', 'ano_publicacao', 'exemplares']
        labels = {
            'titulo': 'Título',
            'autor': 'Autor',
            'isbn': 'ISBN',
            'ano_publicacao': 'Ano de publicação',
            'exemplares': 'Exemplares',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Só mostra autores ativos (não excluídos) no <select>
        self.fields['autor'].queryset = Autor.objects.filter(ativo=True).order_by('nome')
