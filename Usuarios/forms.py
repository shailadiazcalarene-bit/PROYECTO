from django import forms
from .models import *

class RegistroForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['username', 'password']
        widgets = {
            'username': forms.TextInput(attrs={
                "class": "mt-1 block w-full border border-gray-700 rounded-md p-2 bg-gray-800 text-white focus:ring-yellow-500 focus:border-yellow-500",
                "placeholder": "Tu usuario"
            }),
            'password': forms.PasswordInput(attrs={
                "class": "mt-1 block w-full border border-gray-700 rounded-md p-2 bg-gray-800 text-white focus:ring-yellow-500 focus:border-yellow-500",
                "placeholder": "********"
            }),
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        user.rol = 'cliente'
        if commit:
            user.save()
        return user

class CargadorForm(forms.ModelForm):
    class Meta:
        model = Cargador
        fields = ['ubicacion', 'tipo_carga', 'operador', 'estado']


class ReporteForm(forms.ModelForm):
    class Meta:
        model = Reporte
        fields = ['cargador', 'tipo_fallo', 'descripcion', 'foto']
        widgets = {
            'cargador': forms.Select(attrs={
                'class': 'w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400'
            }),
            'tipo_fallo': forms.TextInput(attrs={
                'class': 'w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400',
                'placeholder': 'Ejemplo: No carga correctamente'
            }),
            'descripcion': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400',
                'placeholder': 'Describe el fallo del cargador...'
            }),
            'foto': forms.ClearableFileInput(attrs={
                'class': 'w-full text-sm text-gray-700 border border-gray-300 rounded-md px-3 py-2 cursor-pointer focus:outline-none focus:ring-2 focus:ring-blue-400'
            }),
        }
class ValidacionForm(forms.ModelForm):
    class Meta:
        model = Validacion
        fields = ['confirmado']
        widgets = {
            'confirmado': forms.RadioSelect(choices=[(True, 'Confirmar'), (False, 'Rechazar')])
        }

                
#class SolicitudForm(forms.ModelForm):
#    class Meta:
#        model = Solicitud
#        fields = ['animalS', 'usuarioS', 'accion']
#        widgets = {
#            'animalS': forms.Select(attrs={'class': 'form-select'}),
#            'usuarioS': forms.Select(attrs={'class': 'form-select'}),
#            'accion': forms.Select(attrs={'class': 'form-select'}),
#        }