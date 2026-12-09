from django import forms

from .models import Disciplina


class DisciplinaForm(forms.ModelForm):
    class Meta:
        model = Disciplina
        fields = ['nome']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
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