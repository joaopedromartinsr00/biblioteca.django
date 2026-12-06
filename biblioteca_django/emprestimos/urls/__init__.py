from .leitor_urls import urlpatterns as leitor_urlpatterns
from .emprestimo_urls import urlpatterns as emprestimo_urlpatterns

app_name = 'emprestimos'  # namespace, utilizado dentro dos templates

urlpatterns = leitor_urlpatterns + emprestimo_urlpatterns
