from django import forms

from .models import Endereco, Usuario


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
    
    
class EnderecoForm(forms.ModelForm):
    class Meta:
        model = Endereco
        fields = ['cep', 'logradouro', 'numero', 'bairro', 'cidade', 'estado']
        widgets = {
            'cep': forms.TextInput(attrs={'class': 'form-control campo-gestor', 'maxlength': '9', 'placeholder': '00000-000'}),
            'logradouro': forms.TextInput(attrs={'class': 'form-control campo-gestor'}),
            'numero': forms.TextInput(attrs={'class': 'form-control campo-gestor', 'placeholder': 'Informe manualmente'}),
            'bairro': forms.TextInput(attrs={'class': 'form-control campo-gestor'}),
            'cidade': forms.TextInput(attrs={'class': 'form-control campo-gestor'}),
            'estado': forms.TextInput(attrs={'class': 'form-control campo-gestor', 'maxlength': '2', 'placeholder': 'DF'}),
        }
        labels = {
            'cep': 'CEP',
            'logradouro': 'Rua / Logradouro',
            'numero': 'Número',
            'bairro': 'Bairro',
            'cidade': 'Cidade',
            'estado': 'Estado (UF)',
        }

    def clean_cep(self):
        cep = ''.join(c for c in self.cleaned_data['cep'] if c.isdigit())
        if len(cep) != 8:
            raise forms.ValidationError('Informe um CEP com 8 dígitos.')
        return f'{cep[:5]}-{cep[5:]}'

    def clean_estado(self):
        return self.cleaned_data['estado'].strip().upper()