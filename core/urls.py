from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('atletas/', views.listar_atletas, name='listar_atletas'),
    path('atletas/cadastrar/', views.cadastrar_atleta, name='cadastrar_atleta'),
    path('atletas/<int:atleta_id>/', views.detalhe_atleta, name='detalhe_atleta'),
]