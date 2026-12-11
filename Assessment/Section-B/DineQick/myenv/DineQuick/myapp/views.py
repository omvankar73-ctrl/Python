from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .models import MenuItem


class MenuListView(ListView):
    model = MenuItem
    template_name = 'menu_list.html'
    context_object_name = 'items'
    queryset = MenuItem.objects.select_related('restaurant')


class MenuCreateView(LoginRequiredMixin, CreateView):
    model = MenuItem
    fields = ['name', 'price', 'category', 'available', 'restaurant']
    template_name = 'menu_form.html'
    success_url = reverse_lazy('menu_list')


class MenuUpdateView(LoginRequiredMixin, UpdateView):
    model = MenuItem
    fields = ['name', 'price', 'category', 'available', 'restaurant']
    template_name = 'menu_form.html'
    success_url = reverse_lazy('menu_list')


class MenuDeleteView(LoginRequiredMixin, DeleteView):
    model = MenuItem
    template_name = 'menu_confirm_delete.html'
    success_url = reverse_lazy('menu_list')
