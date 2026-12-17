

from django import forms

from personas.models import Persona


class PersonaForm(forms.ModelForm):
    class Meta:
        model = Persona
        #fields = ["__all__"]
        fields = ['nombre','apellido','cedula','email','tipo','domicilio']
        labels = {'cedula':"Cédula","email":"Correo"}
        
