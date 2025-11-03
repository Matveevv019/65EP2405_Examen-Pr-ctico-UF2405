# coches/views.py

from django.shortcuts import render
from django.views.generic import (
    ListView, 
    DetailView, 
    CreateView, 
    UpdateView, 
    DeleteView
)
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.urls import reverse_lazy

from .models import Coche
from .forms import CocheModelForm # Необходим для CreateView/UpdateView

# ----------------------------------------------------------------------
# ЧАСТЬ 2: Function-Based View (FBV) для листинга и фильтрации
# ----------------------------------------------------------------------
def coche_list_fbv(request):
    """Список автомобилей с фильтрацией по параметру GET (combustible)."""
    
    coches = Coche.objects.all()
    combustible_filter = request.GET.get('combustible')
    
    if combustible_filter:
        coches = coches.filter(combustible=combustible_filter)
        # Использование системы сообщений (messages) - Часть 3
        messages.info(request, f"Filtrando por: {dict(Coche.COMBUSTIBLE).get(combustible_filter)}")

    context = {
        'coches': coches,
        'combustibles_choices': Coche.COMBUSTIBLE
    }
    # Требует создания шаблона: coches/coche_list_fbv.html
    return render(request, 'coches/coche_list_fbv.html', context)


# ----------------------------------------------------------------------
# ЧАСТЬ 3: Class-Based Views (CBV) для полного CRUD
# ----------------------------------------------------------------------

# 1. НАСЛЕДОВАНИЕ ПРЕДСТАВЛЕНИЙ (BaseView - Часть 3, Требование 2)
class BaseCocheView:
    model = Coche
    # reverse_lazy('app_name:url_name')
    success_url = reverse_lazy('coches:coche_list') 
    
# 2. CRUD Представления
class CocheListView(BaseCocheView, ListView):
    pass

class CocheDetailView(BaseCocheView, DetailView):
    pass

class CocheCreateView(LoginRequiredMixin, BaseCocheView, CreateView):
    """Создание нового авто (защищено LoginRequiredMixin)"""
    form_class = CocheModelForm 
    
    def form_valid(self, form):
        response = super().form_valid(form)
        # Использование системы сообщений (messages) - Часть 3
        messages.success(self.request, f"Coche {self.object.modelo} creado correctamente.")
        return response

class CocheUpdateView(LoginRequiredMixin, BaseCocheView, UpdateView):
    """Редактирование авто (защищено LoginRequiredMixin)"""
    form_class = CocheModelForm
    
    def form_valid(self, form):
        response = super().form_valid(form)
        # Использование системы сообщений (messages) - Часть 3
        messages.success(self.request, f"Coche {self.object.modelo} actualizado.")
        return response
        
class CocheDeleteView(LoginRequiredMixin, BaseCocheView, DeleteView):
    """Удаление авто (защищено LoginRequiredMixin)"""
    # Шаблон по умолчанию: coches/coche_confirm_delete.html
    pass