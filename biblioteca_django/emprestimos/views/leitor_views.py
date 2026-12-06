from django.shortcuts import render, redirect, get_object_or_404

from emprestimos.models import Leitor
from emprestimos.forms import LeitorForm


# READ: lista os leitores ativos
def leitor_listar(request):
    leitores = Leitor.objects.filter(ativo=True).order_by('nome')

    context = {
        'leitores': leitores,
    }
    return render(request, 'leitor/listagem_leitor.html', context)


# CREATE
def leitor_novo(request):
    if request.method == 'POST':
        form = LeitorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('emprestimos:leitor-list')
    else:
        form = LeitorForm()

    context = {
        'form': form,
        'titulo': 'Cadastro de leitor',
        'url_voltar': 'emprestimos:leitor-list',
    }
    return render(request, 'leitor/cadastrar_leitor.html', context)


# UPDATE
def leitor_editar(request, leitor_id):
    leitor = get_object_or_404(Leitor, pk=leitor_id, ativo=True)

    if request.method == 'POST':
        form = LeitorForm(request.POST, instance=leitor)
        if form.is_valid():
            form.save()
            return redirect('emprestimos:leitor-list')
    else:
        form = LeitorForm(instance=leitor)

    context = {
        'form': form,
        'titulo': 'Editar leitor',
        'url_voltar': 'emprestimos:leitor-list',
    }
    return render(request, 'leitor/cadastrar_leitor.html', context)


# DELETE (exclusão lógica)
def leitor_excluir(request, leitor_id):
    leitor = get_object_or_404(Leitor, pk=leitor_id, ativo=True)

    if request.method == 'POST':
        leitor.ativo = False
        leitor.save()
        return redirect('emprestimos:leitor-list')

    context = {
        'objeto': leitor,
        'url_voltar': 'emprestimos:leitor-list',
    }
    return render(request, 'global/confirmar_exclusao.html', context)
