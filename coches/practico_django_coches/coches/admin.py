from django.contrib import admin
from .models import Coche, Proveedor, Caracteristica
from django.utils.safestring import mark_safe # Для html в list_display (необязательно)


# ----------------------------------------------------------------------
# Настройка админки для Продавца (Proveedor) (Часть 8)
# ----------------------------------------------------------------------
# coches/admin.py (Скорректированная версия)

@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    # ИСПРАВЛЕНИЕ: Используйте только те поля, которые есть в модели Proveedor.
    list_display = ('nombre',) # Используем только 'nombre' и/или другие существующие поля
    
    # search_fields: поля, по которым можно выполнять поиск (также должны существовать)
    search_fields = ('nombre',)
    
    # list_filter: поля для бокового фильтра (также должны существовать)
    list_filter = ('nombre',) 
    # Если в Proveedor есть булево поле, например, 'es_oficial', 
    # вы можете использовать: list_filter = ('nombre', 'es_oficial')
    
    # ... остальные настройки CocheAdmin ...


# ----------------------------------------------------------------------
# Настройка админки для Автомобиля (Coche) (Часть 8)
# ----------------------------------------------------------------------
@admin.register(Coche)
class CocheAdmin(admin.ModelAdmin):
    list_display = (
        'nombre', 
        'marca', 
        'modelo', 
        'proveedor',         # Отображает связанного поставщика
        'kilometraje', 
        'precio_display',    # Пользовательский метод для красивого вывода
        'fecha_creacion'
    )
    
    # list_filter: поля для бокового фильтра
    list_filter = ('combustible', 'marca', 'proveedor', 'year')
    
    # search_fields: поля, по которым можно выполнять поиск
    search_fields = ('nombre', 'marca', 'modelo')

    # filter_horizontal: удобный виджет для M2M-полей
    filter_horizontal = ('caracteristicas',)

    # Пользовательский метод для отображения цены с символом валюты
    def precio_display(self, obj):
        # Используем свойство @property 'precio' из модели Coche
        return f"{obj.precio} €" 
    precio_display.short_description = 'Precio Venta'
    
    
# ----------------------------------------------------------------------
# Простая регистрация для модели N:M
# ----------------------------------------------------------------------
admin.site.register(Caracteristica)