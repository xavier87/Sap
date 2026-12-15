from django.shortcuts import render
from django.http import HttpResponse
from .models import Persona

# Create your views here.
def inicio(request):
    personas = Persona.objects.all()
    return render(request,"personas/inicio.html",{"todas_personas":personas})

def inicio2(request,comoudquiera):
    return HttpResponse(F'Hola {comoudquiera}')

def detalle(request):
    persona = {
        "nombre": "Xavier",
        "apellido":"Perez",
        "cedula": "0912345675",
        "email": "aperez@dw.com",
        "tipo": "Estudiante",
        "domicilio":{"calle":"Av. 9 de Octubre",
                     "no_calle": 100,
                     "pais": "Ecuador"
                    }

    }
    return render(request,"personas/detalle.html",{"persona1":persona})

def registrar(request):
    return render(request,"personas/nueva.html")
















