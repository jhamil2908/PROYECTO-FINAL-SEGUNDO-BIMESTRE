from django.db import models
from django.utils.text import slugify


class Autor(models.Model):
    nombre = models.CharField(max_length=100, verbose_name='Nombre del autor')
    nacionalidad = models.CharField(max_length=80, blank=True, verbose_name='Nacionalidad')
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Autor'
        verbose_name_plural = 'Autores'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Libro(models.Model):
    titulo = models.CharField(max_length=200, verbose_name='Título')
    slug = models.SlugField(max_length=220, unique=True, blank=True, verbose_name='Slug')
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='libros')
    año_publicacion = models.PositiveIntegerField(verbose_name='Año de publicación')
    disponible = models.BooleanField(default=True, verbose_name='Disponible')
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Libro'
        verbose_name_plural = 'Libros'
        ordering = ['titulo']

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
    nombre_usuario = models.CharField(max_length=100, verbose_name='Nombre del usuario')
    fecha_prestamo = models.DateField(auto_now_add=True)
    fecha_devolucion = models.DateField(null=True, blank=True, verbose_name='Fecha de devolución')
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='activo')
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Préstamo'
        verbose_name_plural = 'Préstamos'
        ordering = ['-creado']

    def __str__(self):
        return f'{self.libro} → {self.nombre_usuario}'
