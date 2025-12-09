from django.db import models
from django.contrib.auth.models import AbstractUser


class Usuario(AbstractUser):
    # ROLES define el tipo de usuario en el sistema
    ROLES = (
        ('admin', 'Administrador'),
        ('cliente', 'Cliente'),
        ('operador', 'Operador')
    )

    rol = models.CharField(max_length=10, choices=ROLES, default='cliente')
    fecha_nac = models.DateField(null=True)

    reputacion = models.IntegerField(default=0) #Medir la confiabilidad de un usuario: cada vez que sus reportes sean confirmados por otros, su reputación aumenta.
    def is_admin(self):
        return self.rol == 'admin'

    def is_cliente(self):
        return self.rol == 'cliente'

    def is_operador(self):
        return self.rol == 'operador'


class Cargador(models.Model):
    ubicacion = models.CharField(max_length=255)
    tipo_carga = models.CharField(max_length=50, choices= [("lento", "Carga Lenta"), ("Rapido", "Carga Rápida"), ("ultra", "Ultra Rápida")],default="lento")  
    operador = models.CharField(max_length=100)#Ese campo sirve para guardar el nombre del operador responsable del cargador.
    estado = models.CharField(max_length=20,choices=[("operativo", "Operativo"), ("reportado", "Reportado"), ("fuera_servicio", "Fuera de servicio")],default="operativo")
    
    def __str__(self):
        return f"{self.ubicacion} - {self.tipo_carga}"


class Reporte(models.Model):
    ESTADOS = [
        ("pendiente", "Pendiente"),
        ("en_proceso", "En proceso"),
        ("resuelto", "Resuelto"),
    ]
    cargador = models.ForeignKey(Cargador, on_delete=models.CASCADE, related_name="reportes")
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="reportes")
    tipo_fallo = models.CharField(max_length=100)
    descripcion = models.TextField()
    creado_en = models.DateTimeField(auto_now_add=True)
    foto = models.ImageField(upload_to="reportes/", null=True, blank=True)
    validaciones = models.IntegerField(default=0)  # votos de confirmación
    estado = models.CharField(max_length=20, choices=ESTADOS, default="pendiente")
    def __str__(self):
        return f"{self.tipo_fallo} en {self.cargador}"


# Para que otros usuarios confirmen o rechacen un reporte.
class Validacion(models.Model):
    reporte = models.ForeignKey(Reporte, on_delete=models.CASCADE, related_name="validaciones_detalle")
    usuario = models.ForeignKey( Usuario, on_delete=models.CASCADE)
    confirmado = models.BooleanField()  # True = confirma, False = rechaza
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("reporte", "usuario")  # un usuario valida solo una vez

    def __str__(self):
        return f"{self.usuario} {'confirmó' if self.confirmado else 'rechazó'} {self.reporte}"


class Notificacion(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="notificaciones")
    mensaje = models.CharField(max_length=255)
    creada_en = models.DateTimeField(auto_now_add=True)
    leida = models.BooleanField(default=False)

    def __str__(self):
        return f"Notificación para {self.usuario}: {self.mensaje}"



#class Solicitud(models.Model):
#    animalS=models.ForeignKey("Animal",  on_delete=models.CASCADE)    
#    usuarioS=models.OneToOneField("Usuario", on_delete=models.CASCADE)
#    fechaS=models.DateTimeField(auto_now_add=True)
#    accion=models.CharField( choices=(('aprobar','aprobar'),('denegar','denegar'),('pendiente', 'Pendiente') ),default='pendiente' )

#    def __str__(self):
#        return f"{self.usuarioS.username} - {self.animalS.nombre} ({self.accion})"
