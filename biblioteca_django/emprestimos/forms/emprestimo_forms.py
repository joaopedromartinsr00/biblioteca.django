from django import forms
from acervo.models import Livro
from emprestimos.models import Leitor, Emprestimo


# Formulário do Empréstimo (usado para cadastro e edição)
class EmprestimoForm(forms.ModelForm):
    class Meta:
        model = Emprestimo
        fields = ['leitor', 'livro', 'data_emprestimo', 'data_devolucao', 'status']
        labels = {
            'leitor': 'Leitor',
            'livro': 'Livro',
            'data_emprestimo': 'Data do empréstimo',
            'data_devolucao': 'Data de devolução',
            'status': 'Status',
        }
        # Campo de data do navegador (calendário)
        widgets = {
            'data_emprestimo': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'data_devolucao': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Só mostra leitores e livros ativos (não excluídos) nos <select>
        self.fields['leitor'].queryset = Leitor.objects.filter(ativo=True).order_by('nome')
        self.fields['livro'].queryset = Livro.objects.filter(ativo=True).order_by('titulo')

    def clean(self):
        dados = super().clean()
        emprestimo = dados.get('data_emprestimo')
        devolucao = dados.get('data_devolucao')
        # Regra de negócio: a devolução não pode ser antes do empréstimo
        if emprestimo and devolucao and devolucao < emprestimo:
            self.add_error('data_devolucao', 'A devolução não pode ser antes do empréstimo.')
        return dados
