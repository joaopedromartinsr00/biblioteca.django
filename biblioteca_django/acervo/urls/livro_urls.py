from django.urls import path
from acervo.views import livro_listar, livro_novo, livro_editar, livro_excluir

urlpatterns = [
    path('livro/listagem/', livro_listar, name='livro-list'),
    path('livro/novo/', livro_novo, name='livro-create'),
    path('livro/<int:livro_id>/editar/', livro_editar, name='livro-update'),
    path('livro/<int:livro_id>/excluir/', livro_excluir, name='livro-delete'),
]
