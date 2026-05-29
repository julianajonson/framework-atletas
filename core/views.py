
from django.shortcuts import render


def home(request):
    return render(request, 'core/home.html')

from .models import Atleta

def listar_atletas(request):
    atletas = Atleta.objects.all()
    return render(request, 'core/listar_atletas.html', {'atletas': atletas})

def detalhe_atleta(request, atleta_id):
    atleta = get_object_or_404(Atleta, id=atleta_id)
    treinos = atleta.treinos.all()

    return render(request, 'core/detalhe_atleta.html', {
        'atleta': atleta,
        'treinos': treinos
    })