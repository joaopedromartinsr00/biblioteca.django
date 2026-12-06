from .autor_urls import urlpatterns as autor_urlpatterns
from .livro_urls import urlpatterns as livro_urlpatterns

app_name = 'acervo'  # namespace, utilizado dentro dos templates

urlpatterns = autor_urlpatterns + livro_urlpatterns
