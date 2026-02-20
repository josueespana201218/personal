from django.urls import path
from .views import PersonaListView, PersonaCreateView, PersonaDetailView

urlpatterns = [
    path('', PersonaListView.as_view(), name='persona_list'),
    path('crear/', PersonaCreateView.as_view(), name='persona_create'),
    path('<int:pk>/', PersonaDetailView.as_view(), name='persona_detail'),
]
