from django.contrib import admin
from emprestimos import models


@admin.register(models.Leitor)  # Registro o Leitor no Portal do Django
class LeitorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'email', 'telefone', 'ativo',)
    search_fields = ('nome', 'email',)


@admin.register(models.Emprestimo)  # Registro o Empréstimo no Portal do Django
class EmprestimoAdmin(admin.ModelAdmin):
    list_display = ('id', 'leitor', 'livro', 'data_emprestimo', 'data_devolucao', 'status', 'ativo',)
    list_filter = ('status', 'ativo',)
