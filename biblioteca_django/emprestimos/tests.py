from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse

from acervo.models import Autor, Livro
from emprestimos.models import Leitor, Emprestimo


class LeitorCrudTest(TestCase):
    def setUp(self):
        self.leitor = Leitor.objects.create(nome='Maria', email='maria@email.com')

    def test_create(self):
        resp = self.client.post(reverse('emprestimos:leitor-create'), {'nome': 'João', 'email': 'joao@email.com', 'telefone': '21999999999'})
        self.assertRedirects(resp, reverse('emprestimos:leitor-list'))
        self.assertTrue(Leitor.objects.filter(email='joao@email.com').exists())

    def test_read(self):
        resp = self.client.get(reverse('emprestimos:leitor-list'))
        self.assertContains(resp, 'Maria')

    def test_update(self):
        self.client.post(reverse('emprestimos:leitor-update', args=[self.leitor.pk]), {'nome': 'Maria Silva', 'email': 'maria@email.com', 'telefone': ''})
        self.leitor.refresh_from_db()
        self.assertEqual(self.leitor.nome, 'Maria Silva')

    def test_delete_logico(self):
        self.client.post(reverse('emprestimos:leitor-delete', args=[self.leitor.pk]))
        self.leitor.refresh_from_db()
        self.assertFalse(self.leitor.ativo)

    def test_email_unico(self):
        resp = self.client.post(reverse('emprestimos:leitor-create'), {'nome': 'Outra', 'email': 'maria@email.com'})
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Leitor.objects.filter(email='maria@email.com').count(), 1)


class EmprestimoCrudTest(TestCase):
    def setUp(self):
        autor = Autor.objects.create(nome='Machado de Assis')
        self.livro = Livro.objects.create(titulo='Dom Casmurro', autor=autor, isbn='9788535910663', ano_publicacao=1899)
        self.leitor = Leitor.objects.create(nome='Maria', email='maria@email.com')
        hoje = date.today()
        self.emp = Emprestimo.objects.create(leitor=self.leitor, livro=self.livro, data_devolucao=hoje + timedelta(days=7))
        self.dados = {'leitor': self.leitor.pk, 'livro': self.livro.pk, 'data_emprestimo': hoje,
                      'data_devolucao': hoje + timedelta(days=14), 'status': 'A'}

    def test_create(self):
        resp = self.client.post(reverse('emprestimos:emprestimo-create'), self.dados)
        self.assertRedirects(resp, reverse('emprestimos:emprestimo-list'))
        self.assertEqual(Emprestimo.objects.count(), 2)

    def test_create_devolucao_antes_do_emprestimo(self):
        self.dados['data_devolucao'] = date.today() - timedelta(days=1)
        resp = self.client.post(reverse('emprestimos:emprestimo-create'), self.dados)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Emprestimo.objects.count(), 1)

    def test_read(self):
        resp = self.client.get(reverse('emprestimos:emprestimo-list'))
        self.assertContains(resp, 'Dom Casmurro')

    def test_update(self):
        self.dados['status'] = 'D'
        self.client.post(reverse('emprestimos:emprestimo-update', args=[self.emp.pk]), self.dados)
        self.emp.refresh_from_db()
        self.assertEqual(self.emp.status, 'D')

    def test_delete_logico(self):
        self.client.post(reverse('emprestimos:emprestimo-delete', args=[self.emp.pk]))
        self.emp.refresh_from_db()
        self.assertFalse(self.emp.ativo)

    def test_status_padrao(self):
        self.assertEqual(self.emp.status, 'A')
