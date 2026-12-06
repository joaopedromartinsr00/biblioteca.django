from django.shortcuts import render, redirect, get_object_or_404

from acervo.models import Livro
from acervo.forms import LivroForm


# READ: lista os livros ativos
def livro_listar(request):
    livros = Livro.objects.filter(ativo=True).order_by('titulo')

    context = {
        'livros': livros,
    }
    return render(request, 'livro/listagem_livro.html', context)


# CREATE
def livro_novo(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('acervo:livro-list')
    else:
        form = LivroForm()

    context = {
        'form': form,
        'titulo': 'Cadastro de livro',
        'url_voltar': 'acervo:livro-list',
    }
    return render(request, 'livro/cadastrar_livro.html', context)


# UPDATE
def livro_editar(request, livro_id):
    livro = get_object_or_404(Livro, pk=livro_id, ativo=True)

    if request.method == 'POST':
        form = LivroForm(request.POST, instance=livro)
        if form.is_valid():
            form.save()
            return redirect('acervo:livro-list')
    else:
        form = LivroForm(instance=livro)

    context = {
        'form': form,
        'titulo': 'Editar livro',
        'url_voltar': 'acervo:livro-list',
    }
    return render(request, 'livro/cadastrar_livro.html', context)


# DELETE (exclusão lógica)
def livro_excluir(request, livro_id):
    livro = get_object_or_404(Livro, pk=livro_id, ativo=True)

    if request.method == 'POST':
        livro.ativo = False
        livro.save()
        return redirect('acervo:livro-list')

    context = {
        'objeto': livro,
        'url_voltar': 'acervo:livro-list',
    }
    return render(request, 'global/confirmar_exclusao.html', context)
