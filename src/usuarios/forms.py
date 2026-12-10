from django import forms

from .models import Usuario


class UsuarioEdicaoForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nome', 'username', 'email']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control campo-gestor'}),
            'username': forms.TextInput(attrs={'class': 'form-control campo-gestor'}),
            'email': forms.EmailInput(attrs={'class': 'form-control campo-gestor'}),
        }
        labels = {
            'nome': 'Nome completo',
            'username': 'Nome de usuário',
            'email': 'E-mail',
        }


class UsuarioForm(UsuarioEdicaoForm):
    senha = forms.CharField(label='Senha', widget=forms.PasswordInput(attrs={'class': 'form-control campo-gestor'}))
    confirmar_senha = forms.CharField(label='Confirme a senha', widget=forms.PasswordInput(attrs={'class': 'form-control campo-gestor'}))

    def clean(self):
        cleaned_data = super().clean()
        senha = cleaned_data.get('senha')
        confirmar_senha = cleaned_data.get('confirmar_senha')
        if senha and confirmar_senha and senha != confirmar_senha:
            self.add_error('confirmar_senha', 'As senhas não conferem.')
        return cleaned_data