from django import forms
from .models import Disciplina, Turma


class DisciplinaForm(forms.ModelForm):
    class Meta:
        model = Disciplina
        fields = ['nome']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control campo-gestor'}),
        }
        labels = {
            'nome': 'Nome da disciplina',
        }

    def clean_nome(self):
        nome = self.cleaned_data['nome'].strip()
        repetida = Disciplina.objects.filter(nome__iexact=nome).exclude(pk=self.instance.pk)
        if repetida.exists():
            raise forms.ValidationError('Já existe uma disciplina com este nome.')
        return nome


class TurmaForm(forms.ModelForm):
    class Meta:
        model = Turma
        fields = ['nome', 'ano_letivo']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control campo-gestor', 'placeholder': '9º ano A'}),
            'ano_letivo': forms.NumberInput(attrs={'class': 'form-control campo-gestor'}),
        }
        labels = {
            'nome': 'Nome da turma',
            'ano_letivo': 'Ano letivo',
        }

    def clean_nome(self):
        return self.cleaned_data['nome'].strip()

    def clean_ano_letivo(self):
        ano = self.cleaned_data['ano_letivo']
        if ano < 1926 or ano > 2100:
            raise forms.ValidationError('Informe um ano letivo válido.')
        return ano

    def clean(self):
        cleaned_data = super().clean()
        nome = cleaned_data.get('nome')
        ano = cleaned_data.get('ano_letivo')
        if nome and ano:
            repetida = Turma.objects.filter(nome__iexact=nome, ano_letivo=ano).exclude(pk=self.instance.pk)
            if repetida.exists():
                raise forms.ValidationError('Já existe uma turma com este nome neste ano letivo.')
        return cleaned_data