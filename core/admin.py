from django.contrib import admin
from .models import Persona


@admin.register(Persona)
class PersonaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'email', 'ciudad', 'calcular_edad')
    list_filter = ('genero', 'estado_civil', 'pais', 'created_at')
    search_fields = ('nombre', 'apellido', 'email', 'ciudad')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Información Personal', {
            'fields': ('nombre', 'apellido', 'email', 'telefono')
        }),
        ('Datos Demográficos', {
            'fields': ('fecha_nacimiento', 'genero', 'nacionalidad')
        }),
        ('Dirección', {
            'fields': ('direccion', 'ciudad', 'pais')
        }),
        ('Información Adicional', {
            'fields': ('estado_civil', 'ocupacion')
        }),
        ('Sistema', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

