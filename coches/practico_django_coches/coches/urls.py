# coches/urls.py
from django.urls import path
from . import views
from . import api_views # Для API

app_name = 'coches' # Именование приложения [cite: 211]

urlpatterns = [
    # FBV (Parte 2)
    path('list/fbv/', views.coche_list_fbv, name='coche_list_fbv'),

    # CBV CRUD (Parte 3)
    path('', views.CocheListView.as_view(), name='coche_list'), 
    path('crear/', views.CocheCreateView.as_view(), name='coche_create'),
    path('<int:pk>/', views.CocheDetailView.as_view(), name='coche_detail'),
    path('editar/<int:pk>/', views.CocheUpdateView.as_view(), name='coche_update'),
    path('eliminar/<int:pk>/', views.CocheDeleteView.as_view(), name='coche_delete'),
    
    # API REST (Parte 7)
    path('api/', api_views.CocheListCreateAPIView.as_view(), name='coche_api_list'),
    path('api/<int:pk>/', api_views.CocheRetrieveUpdateDestroyAPIView.as_view(), name='coche_api_detail'),
]

# В главном urls.py проекта: path('coches/', include('coches.urls', namespace='coches')), [cite: 210]