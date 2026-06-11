from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario, RelacionFamiliar

# Le decimos al panel que queremos ver nuestro modelo de Usuario
# y le indicamos que queremos ver los campos extra (como 'rol' y 'telefono')
@admin.register(Usuario)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'rol', 'telefono')
    fieldsets = UserAdmin.fieldsets + (
        ('Información Extra del Colegio', {'fields': ('rol', 'telefono')}),
    )

# Registramos la tabla de Relación Familiar
@admin.register(RelacionFamiliar)
class RelacionFamiliarAdmin(admin.ModelAdmin):
    list_display = ('representante', 'estudiante', 'parentesco', 'es_contacto_emergencia')