from django import forms

from .models import Disciplina, HorarioAula, Matricula, Turma, TurmaDisciplina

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


class TurmaDisciplinaForm(forms.ModelForm):
    class Meta:
        model = TurmaDisciplina
        fields = ['turma', 'disciplina', 'professor']
        widgets = {
            'turma': forms.Select(attrs={'class': 'form-select campo-gestor'}),
            'disciplina': forms.Select(attrs={'class': 'form-select campo-gestor'}),
            'professor': forms.Select(attrs={'class': 'form-select campo-gestor'}),
        }
        labels = {
            'turma': 'Turma',
            'disciplina': 'Disciplina',
            'professor': 'Professor',
        }

    def clean_turma(self):
        turma = self.cleaned_data['turma']
        if not turma.ativa:
            raise forms.ValidationError('Não é possível alocar em uma turma inativa.')
        return turma

    def clean_professor(self):
        professor = self.cleaned_data['professor']
        if not professor.is_active:
            raise forms.ValidationError('Este professor está inativo.')
        return professor

    def clean_disciplina(self):
        disciplina = self.cleaned_data['disciplina']
        turma = self.cleaned_data.get('turma')
        if turma:
            repetida = TurmaDisciplina.objects.filter(turma=turma, disciplina=disciplina).exclude(pk=self.instance.pk)
            if repetida.exists():
                raise forms.ValidationError('Esta disciplina já está alocada nesta turma.')
        return disciplina


class HorarioAulaForm(forms.ModelForm):
    class Meta:
        model = HorarioAula
        fields = ['dia_semana', 'hora_inicio', 'hora_fim']
        widgets = {
            'dia_semana': forms.Select(attrs={'class': 'form-select campo-gestor'}),
            'hora_inicio': forms.TimeInput(attrs={'class': 'form-control campo-gestor', 'type': 'time'}, format='%H:%M'),
            'hora_fim': forms.TimeInput(attrs={'class': 'form-control campo-gestor', 'type': 'time'}, format='%H:%M'),
        }
        labels = {
            'dia_semana': 'Dia da semana',
            'hora_inicio': 'Hora de início',
            'hora_fim': 'Hora de fim',
        }
        
class MatriculaForm(forms.ModelForm):
    class Meta:
        model = Matricula
        fields = ['turma', 'aluno']
        widgets = {
            'turma': forms.Select(attrs={'class': 'form-select campo-gestor'}),
            'aluno': forms.Select(attrs={'class': 'form-select campo-gestor'}),
        }
        labels = {
            'turma': 'Turma',
            'aluno': 'Aluno',
        }

    def clean_turma(self):
        turma = self.cleaned_data['turma']
        if not turma.ativa:
            raise forms.ValidationError('Não é possível matricular em uma turma inativa.')
        return turma

    def clean_aluno(self):
        aluno = self.cleaned_data['aluno']
        if not aluno.is_active:
            raise forms.ValidationError('Este aluno está inativo.')
        turma = self.cleaned_data.get('turma')
        if turma:
            repetida = Matricula.objects.filter(turma=turma, aluno=aluno).exclude(pk=self.instance.pk)
            if repetida.exists():
                raise forms.ValidationError('Este aluno já está matriculado nesta turma.')
        return aluno