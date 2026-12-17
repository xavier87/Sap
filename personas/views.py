
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse

from personas.forms import PersonaForm
from .models import Persona

# Create your views here.
def inicio(request):
    personas = Persona.objects.all()
    return render(request,"personas/inicio.html",{"todas_personas":personas})

def inicio2(request,comoudquiera):
    return HttpResponse(F'Hola {comoudquiera}')

def detalle(request,id):
    #persona = Persona.objects.get(pk=id)
    persona = get_object_or_404(Persona,pk=id)
    return render(request,"personas/detalle.html",{"persona1":persona})

#PersonaForm = modelform_factory (Persona,exclude=['tipo'])

def registrar(request):
    if request.method == "POST":
        form = PersonaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inicio')

    else: #fase 1 pedir formulario vacio
        form = PersonaForm()
    return render(request,"personas/formulario.html",{'form':form,'titulo':"Registrar persona"})
    
    
def editar(request,id):
    persona = get_object_or_404(Persona,pk=id)
    if request.method == "POST":
        form = PersonaForm(request.POST,instance=persona)
        if form.is_valid():
            form.save()
            return redirect('detalle',id=persona.id)

    else: # if request.method == "GET"
        form = PersonaForm(instance=persona)
    return render(request,"personas/formulario.html",{'form':form,'titulo':'Editar persona'})


def eliminar(request,id):
    persona = get_object_or_404(Persona,pk=id)
    if request.method == "POST":
        persona.delete()
        return redirect('inicio')
    return render(request,"personas/eliminar.html",{'persona':persona,'titulo':'Eliminar persona'})
















