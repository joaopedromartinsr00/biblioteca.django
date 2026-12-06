from django.urls import path
from emprestimos.views import leitor_listar, leitor_novo, leitor_editar, leitor_excluir

urlpatterns = [
    path('leitor/listagem/', leitor_listar, name='leitor-list'),
    path('leitor/novo/', leitor_novo, name='leitor-create'),
    path('leitor/<int:leitor_id>/editar/', leitor_editar, name='leitor-update'),
    path('leitor/<int:leitor_id>/excluir/', leitor_excluir, name='leitor-delete'),
]
