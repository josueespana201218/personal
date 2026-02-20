from django.db import models
from datetime import date


class Persona(models.Model):
    GENERO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otro'),
    ]
    
    ESTADO_CIVIL_CHOICES = [
        ('S', 'Soltero/a'),
        ('C', 'Casado/a'),
        ('D', 'Divorciado/a'),
        ('V', 'Viudo/a'),
    ]
    
    # Datos personales básicos
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField()
    telefono = models.CharField(max_length=20)
    
    # Datos demográficos
    fecha_nacimiento = models.DateField()
    genero = models.CharField(max_length=1, choices=GENERO_CHOICES)
    nacionalidad = models.CharField(max_length=100)
    
    # Datos residenciales
    direccion = models.CharField(max_length=200)
    ciudad = models.CharField(max_length=100)
    pais = models.CharField(max_length=100)
    
    # Datos adicionales
    estado_civil = models.CharField(max_length=1, choices=ESTADO_CIVIL_CHOICES)
    ocupacion = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def calcular_edad(self):
        """Calcula la edad de acuerdo a la fecha de nacimiento"""
        hoy = date.today()
        edad = hoy.year - self.fecha_nacimiento.year
        # Ajustar si el cumpleaños aún no ha ocurrido este año
        if (hoy.month, hoy.day) < (self.fecha_nacimiento.month, self.fecha_nacimiento.day):
            edad -= 1
        return edad
    
    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.calcular_edad()} años)"
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Persona'
        verbose_name_plural = 'Personas'
