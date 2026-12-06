from django.db import models
from django.utils import timezone

from acervo.models import Livro
from emprestimos.models.leitor_models import Leitor


class Emprestimo(models.Model):
    leitor = models.ForeignKey(Leitor, on_delete=models.CASCADE)  # Chave estrangeira
    livro = models.ForeignKey(Livro, on_delete=models.CASCADE)  # Chave estrangeira
    data_emprestimo = models.DateField(default=timezone.localdate)  # Data do empréstimo
    data_devolucao = models.DateField()  # Data prevista de devolução
    ativo = models.BooleanField(default=True)  # Campo de exclusão lógica
    status = models.CharField(
        default='A',
        max_length=1,
        choices=[
            ('A', 'Em andamento'),
            ('D', 'Devolvido'),
            ('X', 'Cancelado'),
        ]
    )

    class Meta:
        verbose_name_plural = 'empréstimos'

    def __str__(self):
        return f'{self.livro} - {self.leitor}'
