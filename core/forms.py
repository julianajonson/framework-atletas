from django import forms
from .models import Atleta


class AtletaForm(forms.ModelForm):
    class Meta:
        model = Atleta
        fields = ['nome', 'idade', 'peso', 'altura', 'modalidade', 'objetivo', 'preparador']
        labels = {
            'nome': 'Nome completo',
            'idade': 'Idade',
            'peso': 'Peso (kg)',
            'altura': 'Altura (m)',
            'modalidade': 'Modalidade esportiva',
            'objetivo': 'Objetivo do treinamento',
            'preparador': 'Preparador físico',
        }
        widgets = {
            'nome': forms.TextInput(attrs={
                'placeholder': 'Ex: João da Silva',
                'class': 'w-full px-4 py-2.5 rounded-lg border border-gray-300 text-sm text-gray-900 placeholder-gray-400 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all duration-200',
            }),
            'idade': forms.NumberInput(attrs={
                'placeholder': 'Ex: 25',
                'min': 1,
                'max': 120,
                'class': 'w-full px-4 py-2.5 rounded-lg border border-gray-300 text-sm text-gray-900 placeholder-gray-400 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all duration-200',
            }),
            'peso': forms.NumberInput(attrs={
                'placeholder': 'Ex: 75.5',
                'step': '0.1',
                'min': 0,
                'class': 'w-full px-4 py-2.5 rounded-lg border border-gray-300 text-sm text-gray-900 placeholder-gray-400 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all duration-200',
            }),
            'altura': forms.NumberInput(attrs={
                'placeholder': 'Ex: 1.80',
                'step': '0.01',
                'min': 0,
                'class': 'w-full px-4 py-2.5 rounded-lg border border-gray-300 text-sm text-gray-900 placeholder-gray-400 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all duration-200',
            }),
            'modalidade': forms.TextInput(attrs={
                'placeholder': 'Ex: Natação, Corrida, Musculação',
                'class': 'w-full px-4 py-2.5 rounded-lg border border-gray-300 text-sm text-gray-900 placeholder-gray-400 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all duration-200',
            }),
            'objetivo': forms.Textarea(attrs={
                'placeholder': 'Descreva o objetivo do atleta...',
                'rows': 3,
                'class': 'w-full px-4 py-2.5 rounded-lg border border-gray-300 text-sm text-gray-900 placeholder-gray-400 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all duration-200 resize-none',
            }),
            'preparador': forms.Select(attrs={
                'class': 'w-full px-4 py-2.5 rounded-lg border border-gray-300 text-sm text-gray-900 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all duration-200 bg-white',
            }),
        }
