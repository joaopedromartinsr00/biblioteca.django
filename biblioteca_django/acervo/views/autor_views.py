from django.shortcuts import render, redirect, get_object_or_404

from acervo.models import Autor
from acervo.forms import AutorForm

# VIEWS -> retornam algo, são funções, request -> response


# READ: lista os autores ativos
def autor_listar(request):
    autores = Autor.objects.filter(ativo=True).order_by('nome')

    context = {
        'autores': autores,
    }
    return render(request, 'autor/listagem_autor.html', context)


# CREATE: GET mostra o formulário vazio, POST salva
def autor_novo(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('acervo:autor-list')
    else:
        form = AutorForm()

    context = {
        'form': form,
        'titulo': 'Cadastro de autor',
        'url_voltar': 'acervo:autor-list',
    }
    return render(request, 'autor/cadastrar_autor.html', context)


# UPDATE: GET mostra o formulário preenchido, POST atualiza
def autor_editar(request, autor_id):
    autor = get_object_or_404(Autor, pk=autor_id, ativo=True)

    if request.method == 'POST':
        form = AutorForm(request.POST, instance=autor)
        if form.is_valid():
            form.save()
            return redirect('acervo:autor-list')
    else:
        form = AutorForm(instance=autor)

    context = {
        'form': form,
        'titulo': 'Editar autor',
        'url_voltar': 'acervo:autor-list',
    }
    return render(request, 'autor/cadastrar_autor.html', context)


# DELETE: exclusão lógica (ativo=False), o registro continua no banco
def autor_excluir(request, autor_id):
    autor = get_object_or_404(Autor, pk=autor_id, ativo=True)

    if request.method == 'POST':
        autor.ativo = False
        autor.save()
        return redirect('acervo:autor-list')

    context = {
        'objeto': autor,
        'url_voltar': 'acervo:autor-list',
    }
    return render(request, 'global/confirmar_exclusao.html', context)
