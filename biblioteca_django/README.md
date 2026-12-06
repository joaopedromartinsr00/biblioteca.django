# Sistema de Biblioteca (Django)

Projeto da disciplina de Estruturas de Dados, desenvolvido em Django com tema livre.
O sistema controla o acervo de uma biblioteca: autores, livros, leitores e empréstimos.

## Como o sistema funciona

O projeto (`biblioteca`) é dividido em dois apps:

| App | Models | Responsabilidade |
|-----|--------|------------------|
| `acervo` | `Autor`, `Livro` | Cadastro dos autores e dos livros (cada livro pertence a um autor) |
| `emprestimos` | `Leitor`, `Emprestimo` | Cadastro dos leitores e registro dos empréstimos (liga um leitor a um livro) |

### Relacionamentos
- `Livro` → `Autor` (ForeignKey): um autor pode ter vários livros.
- `Emprestimo` → `Leitor` e `Emprestimo` → `Livro` (ForeignKey): um empréstimo liga um leitor a um livro.

### Exclusão lógica
Seguindo o padrão da aula, os models têm o campo `ativo`. Ao clicar em **Excluir**, o registro
não é apagado do banco: ele recebe `ativo=False` e deixa de aparecer nas listagens e nos formulários.

### Regras de validação
- E-mail do leitor e ISBN do livro são únicos.
- A data de devolução do empréstimo não pode ser anterior à data do empréstimo.
- Nos formulários, só aparecem autores, leitores e livros ativos.

### Telas (CRUD completo para as 4 entidades)
| Rota | Função |
|------|--------|
| `/` | Página inicial |
| `/autor/listagem/`, `/autor/novo/`, `/autor/<id>/editar/`, `/autor/<id>/excluir/` | CRUD de autores |
| `/livro/...` | CRUD de livros |
| `/leitor/...` | CRUD de leitores |
| `/emprestimo/...` | CRUD de empréstimos (status: Em andamento, Devolvido, Cancelado) |
| `/admin/` | Portal Admin do Django |

### Portal Admin
Todos os models estão registrados no admin com `list_display`, filtros e busca.

## Como executar

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser # para acessar /admin/
python manage.py runserver
```

Acesse http://127.0.0.1:8000/

## Testes de CRUD

```bash
python manage.py test
```

## Estrutura (mesmo padrão do projeto da aula)

```
biblioteca/              configurações do projeto e urls principais
acervo/                  app: Autor e Livro
  models/                autor_models.py, livro_models.py
  forms/                 autor_forms.py, livro_forms.py
  views/                 autor_views.py, livro_views.py (funções)
  urls/                  autor_urls.py, livro_urls.py
emprestimos/             app: Leitor e Emprestimo (mesma organização)
templates/
  global/                base.html, _head.html, _footer.html, confirmar_exclusao.html
  partials/              _header.html, _formulario.html
  autor/ livro/ leitor/ emprestimo/   listagem_*.html e cadastrar_*.html
static/style.css
```
