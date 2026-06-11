from django.contrib.auth.models import AbstractUser
from django.db import models

# 1. TABLA USUARIOS
class Usuario(AbstractUser):
    # Opciones de roles
    ROLES = (
        ('admin', 'Administrador'),
        ('profesor', 'Profesor'),
        ('estudiante', 'Estudiante'),
        ('representante', 'Representante'),
    )
    
    rol = models.CharField(max_length=20, choices=ROLES, default='estudiante')
    telefono = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        # Esto es para que en el panel de admin se vea el nombre completo
        return f"{self.username} - {self.get_rol_display()}"


# 2. TABLA RELACIÓN FAMILIAR
class RelacionFamiliar(models.Model):
    representante = models.ForeignKey(
        Usuario, 
        on_delete=models.CASCADE, 
        limit_choices_to={'rol': 'representante'},
        related_name='hijos_registrados'
    )
    
    estudiante = models.ForeignKey(
        Usuario, 
        on_delete=models.CASCADE, 
        limit_choices_to={'rol': 'estudiante'},
        related_name='representantes_legales'
    )
    
    parentesco = models.CharField(max_length=50) # Ej: Madre, Padre
    es_contacto_emergencia = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.representante.username} es {self.parentesco} de {self.estudiante.username}"