from django.urls import path
from emprestimos.views import emprestimo_listar, emprestimo_novo, emprestimo_editar, emprestimo_excluir

urlpatterns = [
    path('emprestimo/listagem/', emprestimo_listar, name='emprestimo-list'),
    path('emprestimo/novo/', emprestimo_novo, name='emprestimo-create'),
    path('emprestimo/<int:emprestimo_id>/editar/', emprestimo_editar, name='emprestimo-update'),
    path('emprestimo/<int:emprestimo_id>/excluir/', emprestimo_excluir, name='emprestimo-delete'),
]
