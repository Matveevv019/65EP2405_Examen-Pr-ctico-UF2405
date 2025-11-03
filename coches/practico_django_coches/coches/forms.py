# coches/forms.py
from django import forms
from .models import Coche

class CocheModelForm(forms.ModelForm): 
    
    class Meta:
        model = Coche
        fields = ['nombre', 'marca', 'modelo', 'year', 'combustible', 'kilometraje', '_precio', 'proveedor', 'caracteristicas']
        
    def clean_precio(self):
        """Пользовательская валидация: цена должна быть > 0."""
        precio = self.cleaned_data.get('_precio')
        if precio <= 0: 
            raise forms.ValidationError("El precio del coche debe ser mayor a 0.")
        return precio

    def clean_kilometraje(self):
        """Пользовательская валидация: пробег не может быть отрицательным."""
        kms = self.cleaned_data.get('kilometraje')
        if kms < 0:
            raise forms.ValidationError("El kilometraje no puede ser negativo.")
        return kms