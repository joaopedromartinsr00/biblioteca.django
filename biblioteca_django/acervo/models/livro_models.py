from django.db import models
from django.utils import timezone

from acervo.models.autor_models import Autor


class Livro(models.Model):
    titulo = models.CharField(max_length=150)  # Título do livro.
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)  # Chave estrangeira
    isbn = models.CharField(max_length=13, unique=True)  # ISBN com 13 dígitos, sem traço.
    ano_publicacao = models.PositiveIntegerField()  # Ano de publicação.
    exemplares = models.PositiveIntegerField(default=1)  # Quantidade de exemplares.
    criacao_data = models.DateTimeField(default=timezone.now)  # Data/hora do cadastro
    ativo = models.BooleanField(default=True)  # Campo de exclusão lógica

    def __str__(self):
        return self.titulo
