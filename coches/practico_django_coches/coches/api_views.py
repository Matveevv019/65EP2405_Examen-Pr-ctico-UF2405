# coches/api_views.py 
from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Coche
from .serializers import CocheSerializer

class CocheListCreateAPIView(generics.ListCreateAPIView): 
    """GET (list) y POST (create)."""
    queryset = Coche.objects.all()
    serializer_class = CocheSerializer
    
    # Добавление фильтров, поиска и сортировки [cite: 236, 237]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['marca', 'combustible', 'year'] # Фильтр точного соответствия
    search_fields = ['modelo', 'nombre'] # Поиск по тексту
    ordering_fields = ['precio', 'year'] # Сортировка

class CocheRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView): 
    """GET (detalle), PUT/PATCH (editar) y DELETE (eliminar)."""
    queryset = Coche.objects.all()
    serializer_class = CocheSerializer