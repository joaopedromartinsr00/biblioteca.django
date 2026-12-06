from django.contrib import admin
from acervo import models


@admin.register(models.Autor)  # Registro o Autor no Portal do Django
class AutorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'nacionalidade', 'ativo',)
    search_fields = ('nome',)


@admin.register(models.Livro)  # Registro o Livro no Portal do Django
class LivroAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'autor', 'isbn', 'ano_publicacao', 'exemplares', 'ativo',)
    list_filter = ('ativo', 'autor',)
    search_fields = ('titulo', 'isbn',)
