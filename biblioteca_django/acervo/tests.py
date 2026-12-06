from django.test import TestCase
from django.urls import reverse

from acervo.models import Autor, Livro


class AutorCrudTest(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(nome='Machado de Assis', nacionalidade='Brasileira')

    def test_create(self):
        resp = self.client.post(reverse('acervo:autor-create'), {'nome': 'Clarice Lispector', 'nacionalidade': 'Brasileira'})
        self.assertRedirects(resp, reverse('acervo:autor-list'))
        self.assertTrue(Autor.objects.filter(nome='Clarice Lispector').exists())

    def test_create_invalido(self):
        resp = self.client.post(reverse('acervo:autor-create'), {'nome': ''})
        self.assertEqual(resp.status_code, 200)  # volta ao formulário com erro
        self.assertEqual(Autor.objects.count(), 1)

    def test_read(self):
        resp = self.client.get(reverse('acervo:autor-list'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Machado de Assis')

    def test_update(self):
        self.client.post(reverse('acervo:autor-update', args=[self.autor.pk]), {'nome': 'Machado', 'nacionalidade': 'BR'})
        self.autor.refresh_from_db()
        self.assertEqual(self.autor.nome, 'Machado')

    def test_delete_logico(self):
        resp = self.client.post(reverse('acervo:autor-delete', args=[self.autor.pk]))
        self.assertRedirects(resp, reverse('acervo:autor-list'))
        self.autor.refresh_from_db()
        self.assertFalse(self.autor.ativo)  # continua no banco, só ficou inativo
        self.assertNotContains(self.client.get(reverse('acervo:autor-list')), 'Machado de Assis')

    def test_editar_inexistente_retorna_404(self):
        resp = self.client.get(reverse('acervo:autor-update', args=[999]))
        self.assertEqual(resp.status_code, 404)


class LivroCrudTest(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(nome='Machado de Assis')
        self.livro = Livro.objects.create(titulo='Dom Casmurro', autor=self.autor, isbn='9788535910663', ano_publicacao=1899)
        self.dados = {'titulo': 'Memórias Póstumas', 'autor': self.autor.pk, 'isbn': '9788535911111',
                      'ano_publicacao': 1881, 'exemplares': 3}

    def test_create(self):
        resp = self.client.post(reverse('acervo:livro-create'), self.dados)
        self.assertRedirects(resp, reverse('acervo:livro-list'))
        self.assertTrue(Livro.objects.filter(titulo='Memórias Póstumas').exists())

    def test_create_isbn_repetido(self):
        self.dados['isbn'] = self.livro.isbn
        resp = self.client.post(reverse('acervo:livro-create'), self.dados)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Livro.objects.count(), 1)

    def test_read(self):
        resp = self.client.get(reverse('acervo:livro-list'))
        self.assertContains(resp, 'Dom Casmurro')

    def test_update(self):
        self.dados.update({'titulo': 'Dom Casmurro (ed. 2)', 'isbn': self.livro.isbn})
        self.client.post(reverse('acervo:livro-update', args=[self.livro.pk]), self.dados)
        self.livro.refresh_from_db()
        self.assertEqual(self.livro.titulo, 'Dom Casmurro (ed. 2)')

    def test_delete_logico(self):
        self.client.post(reverse('acervo:livro-delete', args=[self.livro.pk]))
        self.livro.refresh_from_db()
        self.assertFalse(self.livro.ativo)

    def test_str(self):
        self.assertEqual(str(self.livro), 'Dom Casmurro')

    def test_form_so_lista_autores_ativos(self):
        inativo = Autor.objects.create(nome='Autor Removido', ativo=False)
        resp = self.client.get(reverse('acervo:livro-create'))
        self.assertContains(resp, 'Machado de Assis')
        self.assertNotContains(resp, inativo.nome)
