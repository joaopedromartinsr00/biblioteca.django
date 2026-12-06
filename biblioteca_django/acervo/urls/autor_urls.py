from django.urls import path
from acervo.views import autor_listar, autor_novo, autor_editar, autor_excluir

urlpatterns = [
    path('autor/listagem/', autor_listar, name='autor-list'),  # biblioteca.com/autor/listagem/
    path('autor/novo/', autor_novo, name='autor-create'),  # biblioteca.com/autor/novo/
    path('autor/<int:autor_id>/editar/', autor_editar, name='autor-update'),
    path('autor/<int:autor_id>/excluir/', autor_excluir, name='autor-delete'),
]
