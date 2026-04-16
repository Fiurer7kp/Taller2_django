from django.db import models

class Solicitud(models.Model):
    TIPO_OPCIONES = [
        ('academica', 'Académica'),
        ('administrativa', 'Administrativa'),
        ('tecnica', 'Técnica'),
        ('otra', 'Otra'),
    ]

    nombre_solicitante = models.CharField(max_length=150)
    documento_identidad = models.CharField(max_length=50)
    correo_electronico = models.EmailField()
    telefono_contacto = models.CharField(max_length=15)
    tipo_solicitud = models.CharField(max_length=20, choices=TIPO_OPCIONES)
    asunto = models.CharField(max_length=100)
    descripcion_detallada = models.TextField()
    fecha_solicitud = models.DateField(auto_now_add=True)
    archivo_adjunto = models.FileField(upload_to='solicitudes/', blank=True, null=True)

    def __str__(self):
        return f"{self.nombre_solicitante} - {self.asunto}"
