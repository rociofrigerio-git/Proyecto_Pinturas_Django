from django.db import models

class Usuario(models.Model):
    nombre_usuario = models.TextField(max_length=15)
    password_usuario = models.TextField(max_length=20)

    def __str__(self):
        return str(self.nombre_usuario) + " - " + str(self.password_usuario) 



class Estilo(models.Model):
    nombre_estilo = models.TextField(max_length=100)

    def __str__(self):
        return str(self.nombre_estilo) 


class Pintura(models.Model):
    titulo_pintura = models.TextField(max_length=100)
    estilo = models.ForeignKey(Estilo, on_delete=models.CASCADE)
    precio_pintura = models.IntegerField(null=False)

    def __str__(self):
        return str(self.titulo_pintura) + " - " + str(self.estilo)  + " - " + str(self.precio_pintura) 


class Historial(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    descripcion_historial = models.TextField(max_length=200)
    tabla_afectada_historial = models.TextField(max_length=100)
    fecha_hora_historial = models.DateTimeField()

    def __str__(self):
        return str(self.usuario) + " - " + str(self.descripcion_historial)  + " - " + str(self.tabla_afectada_historial)  + " - " + str(self.fecha_hora_historial) 

