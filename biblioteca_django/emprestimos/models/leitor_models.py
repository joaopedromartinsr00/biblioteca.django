from django.db import models
from django.utils import timezone


class Leitor(models.Model):
    nome = models.CharField(max_length=100)  # Nome do leitor.
    email = models.EmailField(unique=True)  # E-mail de contato (único).
    telefone = models.CharField(max_length=20, blank=True)  # Telefone (opcional).
    criacao_data = models.DateTimeField(default=timezone.now)  # Data/hora do cadastro
    ativo = models.BooleanField(default=True)  # Campo de exclusão lógica

    class Meta:
        verbose_name_plural = 'leitores'

    def __str__(self):
        return self.nome
