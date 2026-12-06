from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render
import acervo.urls
import emprestimos.urls


def index(request):
    return render(request, 'index.html')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('', include(acervo.urls)),  # Preciso chamar as urls do app acervo
    path('', include(emprestimos.urls)),  # Preciso chamar as urls do app emprestimos
]

# www.biblioteca.com/
# www.biblioteca.com/autor/listagem/  | /autor/novo/ | /autor/id/editar/ | /autor/id/excluir/
# www.biblioteca.com/livro/...  | /leitor/...  | /emprestimo/...
