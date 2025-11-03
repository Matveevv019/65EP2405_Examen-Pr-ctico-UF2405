# coches/serializers.py
from rest_framework import serializers
from .models import Coche

class CocheSerializer(serializers.ModelSerializer): 
    # Используем геттер 'precio' вместо внутреннего поля '_precio'
    precio = serializers.DecimalField(max_digits=10, decimal_places=2, source='_precio')

    class Meta:
        model = Coche
        fields = ['id', 'nombre', 'marca', 'modelo', 'year', 'combustible', 'kilometraje', 'precio', 'proveedor']


