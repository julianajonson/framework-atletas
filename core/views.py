
from django.shortcuts import render, get_object_or_404, redirect

from .models import Atleta
from .forms import AtletaForm


def home(request):
    return render(request, 'core/home.html')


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


def cadastrar_atleta(request):
    if request.method == 'POST':
        form = AtletaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_atletas')
    else:
        form = AtletaForm()

    return render(request, 'core/cadastrar_atleta.html', {'form': form})