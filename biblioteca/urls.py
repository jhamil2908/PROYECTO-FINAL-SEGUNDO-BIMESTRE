from django.urls import path
from . import views

app_name = 'biblioteca'

urlpatterns = [
    # Libros
    path('', views.lista_libros, name='lista_libros'),
    path('libros/nuevo/', views.crear_libro, name='crear_libro'),
    path('libros/editar/<int:libro_id>/', views.editar_libro, name='editar_libro'),
    path('libros/eliminar/<int:libro_id>/', views.eliminar_libro, name='eliminar_libro'),
    # Autores
    path('autores/', views.lista_autores, name='lista_autores'),
    path('autores/nuevo/', views.crear_autor, name='crear_autor'),
    path('autores/editar/<int:autor_id>/', views.editar_autor, name='editar_autor'),
    path('autores/eliminar/<int:autor_id>/', views.eliminar_autor, name='eliminar_autor'),
    # Préstamos
    path('prestamos/', views.lista_prestamos, name='lista_prestamos'),
    path('prestamos/nuevo/', views.crear_prestamo, name='crear_prestamo'),
    path('prestamos/editar/<int:prestamo_id>/', views.editar_prestamo, name='editar_prestamo'),
    path('prestamos/eliminar/<int:prestamo_id>/', views.eliminar_prestamo, name='eliminar_prestamo'),
]
