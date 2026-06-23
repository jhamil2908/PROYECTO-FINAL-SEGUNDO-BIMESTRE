from django.db import models
from django.utils.text import slugify


class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=80, blank=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name_plural = 'Autores'


class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='libros')
    año_publicacion = models.PositiveIntegerField()
    disponible = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titulo)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo


class Prestamo(models.Model):
    ESTADO_CHOICES = [
        ('activo', 'Activo'),
        ('devuelto', 'Devuelto'),
    ]
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE, related_name='prestamos')
    nombre_usuario = models.CharField(max_length=100)
    fecha_prestamo = models.DateField(auto_now_add=True)
    fecha_devolucion = models.DateField(null=True, blank=True)
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='activo')

    def __str__(self):
        return f'{self.libro} → {self.nombre_usuario}'

    class Meta:
        verbose_name_plural = 'Préstamos'
