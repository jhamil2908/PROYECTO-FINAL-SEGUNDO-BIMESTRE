from django.urls import path
from . import views

urlpatterns = [
    # Autores
    path('autores/', views.autor_lista, name='autor_lista'),
    path('autores/nuevo/', views.autor_crear, name='autor_crear'),
    path('autores/<int:pk>/editar/', views.autor_editar, name='autor_editar'),
    path('autores/<int:pk>/eliminar/', views.autor_eliminar, name='autor_eliminar'),

    # Libros
    path('', views.libro_lista, name='libro_lista'),
    path('libros/nuevo/', views.libro_crear, name='libro_crear'),
    path('libros/<int:pk>/editar/', views.libro_editar, name='libro_editar'),
    path('libros/<int:pk>/eliminar/', views.libro_eliminar, name='libro_eliminar'),

    # Préstamos
    path('prestamos/', views.prestamo_lista, name='prestamo_lista'),
    path('prestamos/nuevo/', views.prestamo_crear, name='prestamo_crear'),
    path('prestamos/<int:pk>/editar/', views.prestamo_editar, name='prestamo_editar'),
    path('prestamos/<int:pk>/eliminar/', views.prestamo_eliminar, name='prestamo_eliminar'),
]
