# coches/models.py
from django.db import models
from django.contrib.auth.models import User

# ----------------------------------------------------------------------
# 1. (BaseEntidad)
# ----------------------------------------------------------------------
class BaseEntidad(models.Model):
    """Абстрактный базовый класс для общих атрибутов (название, даты)."""
    nombre = models.CharField(max_length=255, verbose_name="Nombre") 
    fecha_creacion = models.DateTimeField(auto_now_add=True) 
    fecha_modificacion = models.DateTimeField(auto_now=True) 

    class Meta:
        abstract = True # Объявление класса абстрактным [cite: 166]

    def __str__(self):
        return self.nombre

    def mostrar_info(self):
        """Полиморфный метод: базовое описание."""
        return f"Entidad Base: {self.nombre}"

# 1:N Отношение: Поставщик
class Proveedor(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.nombre

# N:M Отношение: Характеристики
class Caracteristica(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    
    def __str__(self):
        return self.nombre

# Основная модель
class Coche(BaseEntidad):
    COMBUSTIBLE = [('G', 'Gasolina'), ('D', 'Diesel'), ('E', 'Eléctrico')]
    
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=150)
    year = models.IntegerField(verbose_name="Año de Fabricación")
    combustible = models.CharField(max_length=1, choices=COMBUSTIBLE)
    kilometraje = models.IntegerField(default=0)
    
    # 1:N Связь [cite: 176]
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE, related_name='coches')
    # N:M Связь [cite: 178]
    caracteristicas = models.ManyToManyField(Caracteristica)

    # Атрибут для инкапсуляции (используем префикс _)
    _precio = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # ----------------------------------------------------------------------
    # 2. ИНКАПСУЛЯЦИЯ (@property y @setter) [cite: 171]
    # ----------------------------------------------------------------------
    @property
    def precio(self):
        """Getter: Возвращает цену."""
        return self._precio

    @precio.setter
    def precio(self, value):
        """Setter: Устанавливает цену, контролируя положительное значение."""
        if value < 0:
            raise ValueError("El precio no puede ser negativo.")
        self._precio = value

    # ----------------------------------------------------------------------
    # 3. ПОЛИМОРФИЗМ (Переопределение метода) [cite: 172]
    # ----------------------------------------------------------------------
    def mostrar_info(self):
        """Полиморфный метод: показывает детальную информацию о машине."""
        return f"Coche: {self.marca} {self.modelo} ({self.year}) - {self.precio}€"

    def calcular_descuento(self, porcentaje): 
        """Метод, демонстрирующий бизнес-логику."""
        return self.precio * (1 - porcentaje / 100)
    
    class Meta:
        verbose_name = "Coche"
        verbose_name_plural = "Coches"

# 1:1 Отношение [cite: 175]
class PerfilUsuario(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    ciudad = models.CharField(max_length=100)