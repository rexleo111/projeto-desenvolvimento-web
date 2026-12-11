from django import forms
from django.utils import timezone

from .models import Frequencia, Nota, ObservacaoPedagogica


class NotaForm(forms.ModelForm):
    class Meta:
        model = Nota
        fields = ['matricula', 'tipo', 'valor']
        widgets = {
            'matricula': forms.Select(attrs={'class': 'form-select campo-gestor'}),
            'tipo': forms.Select(attrs={'class': 'form-select campo-gestor'}),
            'valor': forms.NumberInput(attrs={'class': 'form-control campo-gestor', 'step': '0.1', 'min': '0', 'max': '10'}),
        }
        labels = {
            'matricula': 'Aluno',
            'tipo': 'Tipo da nota',
            'valor': 'Nota',
        }

    def clean_valor(self):
        valor = self.cleaned_data['valor']
        if valor < 0 or valor > 10:
            raise forms.ValidationError('A nota deve estar entre 0 e 10.')
        return valor

    def clean(self):
        cleaned_data = super().clean()
        matricula = cleaned_data.get('matricula')
        tipo = cleaned_data.get('tipo')
        if matricula and tipo == 'FINAL':
            repetida = Nota.objects.filter(
                matricula=matricula,
                turma_disciplina=self.instance.turma_disciplina,
                tipo='FINAL',
            ).exclude(pk=self.instance.pk)
            if repetida.exists():
                raise forms.ValidationError('Este aluno já tem nota final. Altere a nota existente.')
        return cleaned_data


class FrequenciaForm(forms.ModelForm):
    class Meta:
        model = Frequencia
        fields = ['matricula', 'data', 'presente']
        widgets = {
            'matricula': forms.Select(attrs={'class': 'form-select campo-gestor'}),
            'data': forms.DateInput(attrs={'class': 'form-control campo-gestor', 'type': 'date'}, format='%Y-%m-%d'),
            'presente': forms.Select(attrs={'class': 'form-select campo-gestor'}, choices=[(True, 'Presente'), (False, 'Ausente')]),
        }
        labels = {
            'matricula': 'Aluno',
            'data': 'Data da aula',
            'presente': 'Frequência',
        }

    def clean_data(self):
        data = self.cleaned_data['data']
        if data > timezone.localdate():
            raise forms.ValidationError('Não é possível registrar frequência em data futura.')
        return data

    def clean(self):
        cleaned_data = super().clean()
        matricula = cleaned_data.get('matricula')
        data = cleaned_data.get('data')
        if matricula and data:
            repetida = Frequencia.objects.filter(
                matricula=matricula,
                turma_disciplina=self.instance.turma_disciplina,
                data=data,
            ).exclude(pk=self.instance.pk)
            if repetida.exists():
                raise forms.ValidationError('Já existe chamada deste aluno nesta disciplina nesta data.')
        return cleaned_data


class ObservacaoForm(forms.ModelForm):
    class Meta:
        model = ObservacaoPedagogica
        fields = ['aluno', 'texto']
        widgets = {
            'aluno': forms.Select(attrs={'class': 'form-select campo-gestor'}),
            'texto': forms.Textarea(attrs={'class': 'form-control campo-textarea-portal', 'rows': 5}),
        }
        labels = {
            'aluno': 'Aluno',
            'texto': 'Observação',
        }