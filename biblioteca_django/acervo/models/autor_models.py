from django.db import models
from django.utils import timezone


class Autor(models.Model):
    nome = models.CharField(max_length=100)  # Nome do autor.
    nacionalidade = models.CharField(max_length=50, blank=True)  # Nacionalidade (opcional).
    criacao_data = models.DateTimeField(default=timezone.now)  # Data/hora do cadastro
    ativo = models.BooleanField(default=True)  # Campo de exclusão lógica

    class Meta:
        verbose_name_plural = 'autores'

    def __str__(self):
        return self.nome
