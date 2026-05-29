from django.db import models


class Preparador(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nome


class Atleta(models.Model):
    preparador = models.ForeignKey(
        Preparador,
        on_delete=models.CASCADE,
        related_name='atletas'
    )
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    peso = models.FloatField()
    altura = models.FloatField()
    modalidade = models.CharField(max_length=100)
    objetivo = models.CharField(max_length=200)

    def __str__(self):
        return self.nome


class Treino(models.Model):
    atleta = models.ForeignKey(
        Atleta,
        on_delete=models.CASCADE,
        related_name='treinos'
    )
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    concluido = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo