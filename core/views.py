from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, DetailView
from django.urls import reverse_lazy
from .models import Persona
from .forms import PersonaForm


class PersonaListView(ListView):
    model = Persona
    template_name = 'core/persona_lista.html'
    context_object_name = 'personas'
    paginate_by = 10


class PersonaCreateView(CreateView):
    model = Persona
    form_class = PersonaForm
    template_name = 'core/persona_forma.html'
    success_url = reverse_lazy('persona_list')


class PersonaDetailView(DetailView):
    model = Persona
    template_name = 'core/persona_detalle.html'
    context_object_name = 'persona'

