from django.db import models

# Create your models here.
class Domicilio(models.Model):
    calle = models.CharField(max_length=50)
    no_calle = models.IntegerField()
    pais = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.calle} {self.no_calle}"




class Persona(models.Model):
    TIPOS = [
        ("estudiante","Estudiante"),
        ("docente","Docente"),
        ("administrativo","Administrativo")
    ]

    nombre = models.CharField(max_length=30)
    apellido = models.CharField(max_length=30)
    cedula = models.CharField(max_length=10,unique=True)
    email = models.EmailField()
    tipo = models.CharField(max_length=20,choices=TIPOS,default="estudiante")
    domicilio = models.ForeignKey(
        Domicilio,
        on_delete=models.SET_NULL,
        null=True)

    #domicilio = models.ForeignKey(
    #        Domicilio,
    #        on_delete=models.CASCADE,
    #        null=True,
    #        blank=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"