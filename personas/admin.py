from django.contrib import admin
from .models import Domicilio, Persona

# Register your models here.
class PersonaAdmin(admin.ModelAdmin):
    list_display = ("nombre","apellido","cedula","email","tipo")

admin.site.register(Persona,PersonaAdmin)
admin.site.register(Domicilio)