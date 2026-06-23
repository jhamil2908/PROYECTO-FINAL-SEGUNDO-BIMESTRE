from django import forms
from .models import Autor, Libro, Prestamo


class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nombre', 'nacionalidad']


class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = ['titulo', 'autor', 'año_publicacion', 'disponible']


class PrestamoForm(forms.ModelForm):
    class Meta:
        model = Prestamo
        fields = ['libro', 'nombre_usuario', 'fecha_devolucion', 'estado']
        widgets = {
            'fecha_devolucion': forms.DateInput(attrs={'type': 'date'}),
        }
