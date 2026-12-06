from django.shortcuts import render, redirect, get_object_or_404

from emprestimos.models import Emprestimo
from emprestimos.forms import EmprestimoForm


# READ: lista os empréstimos ativos
def emprestimo_listar(request):
    emprestimos = Emprestimo.objects.filter(ativo=True).order_by('-data_emprestimo')

    context = {
        'emprestimos': emprestimos,
    }
    return render(request, 'emprestimo/listagem_emprestimo.html', context)


# CREATE
def emprestimo_novo(request):
    if request.method == 'POST':
        form = EmprestimoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('emprestimos:emprestimo-list')
    else:
        form = EmprestimoForm()

    context = {
        'form': form,
        'titulo': 'Cadastro de empréstimo',
        'url_voltar': 'emprestimos:emprestimo-list',
    }
    return render(request, 'emprestimo/cadastrar_emprestimo.html', context)


# UPDATE
def emprestimo_editar(request, emprestimo_id):
    emprestimo = get_object_or_404(Emprestimo, pk=emprestimo_id, ativo=True)

    if request.method == 'POST':
        form = EmprestimoForm(request.POST, instance=emprestimo)
        if form.is_valid():
            form.save()
            return redirect('emprestimos:emprestimo-list')
    else:
        form = EmprestimoForm(instance=emprestimo)

    context = {
        'form': form,
        'titulo': 'Editar empréstimo',
        'url_voltar': 'emprestimos:emprestimo-list',
    }
    return render(request, 'emprestimo/cadastrar_emprestimo.html', context)


# DELETE (exclusão lógica)
def emprestimo_excluir(request, emprestimo_id):
    emprestimo = get_object_or_404(Emprestimo, pk=emprestimo_id, ativo=True)

    if request.method == 'POST':
        emprestimo.ativo = False
        emprestimo.save()
        return redirect('emprestimos:emprestimo-list')

    context = {
        'objeto': emprestimo,
        'url_voltar': 'emprestimos:emprestimo-list',
    }
    return render(request, 'global/confirmar_exclusao.html', context)
