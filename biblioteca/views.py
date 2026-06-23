from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Autor, Libro, Prestamo
from .forms import AutorForm, LibroForm, PrestamoForm


def solo_admin(user):
    return user.is_staff or user.is_superuser


# ── AUTORES ────────────────────────────────────────────────────────────────────

def lista_autores(request):
    autores = Autor.objects.all()
    return render(request, 'biblioteca/lista_autores.html', {'autores': autores})


@login_required
def crear_autor(request):
    form = AutorForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Autor creado correctamente.')
        return redirect('biblioteca:lista_autores')
    return render(request, 'biblioteca/formulario_autor.html', {'form': form})


@login_required
def editar_autor(request, autor_id):
    autor = get_object_or_404(Autor, id=autor_id)
    form = AutorForm(request.POST or None, instance=autor)
    if form.is_valid():
        form.save()
        messages.success(request, 'Autor actualizado.')
        return redirect('biblioteca:lista_autores')
    return render(request, 'biblioteca/formulario_autor.html', {'form': form})


@user_passes_test(solo_admin)
def eliminar_autor(request, autor_id):
    autor = get_object_or_404(Autor, id=autor_id)
    if request.method == 'POST':
        autor.delete()
        messages.success(request, 'Autor eliminado.')
        return redirect('biblioteca:lista_autores')
    return render(request, 'biblioteca/confirmar_eliminacion.html', {'objeto': autor, 'tipo': 'autor'})


# ── LIBROS ─────────────────────────────────────────────────────────────────────

def lista_libros(request):
    libros = Libro.objects.select_related('autor').all()
    return render(request, 'biblioteca/lista_libros.html', {'libros': libros})


@login_required
def crear_libro(request):
    form = LibroForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Libro creado correctamente.')
        return redirect('biblioteca:lista_libros')
    return render(request, 'biblioteca/formulario_libro.html', {'form': form})


@login_required
def editar_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    form = LibroForm(request.POST or None, instance=libro)
    if form.is_valid():
        form.save()
        messages.success(request, 'Libro actualizado.')
        return redirect('biblioteca:lista_libros')
    return render(request, 'biblioteca/formulario_libro.html', {'form': form})


@user_passes_test(solo_admin)
def eliminar_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    if request.method == 'POST':
        libro.delete()
        messages.success(request, 'Libro eliminado.')
        return redirect('biblioteca:lista_libros')
    return render(request, 'biblioteca/confirmar_eliminacion.html', {'objeto': libro, 'tipo': 'libro'})


# ── PRÉSTAMOS ──────────────────────────────────────────────────────────────────

def lista_prestamos(request):
    prestamos = Prestamo.objects.select_related('libro').all()
    return render(request, 'biblioteca/lista_prestamos.html', {'prestamos': prestamos})


@login_required
def crear_prestamo(request):
    form = PrestamoForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Préstamo registrado.')
        return redirect('biblioteca:lista_prestamos')
    return render(request, 'biblioteca/formulario_prestamo.html', {'form': form})


@login_required
def editar_prestamo(request, prestamo_id):
    prestamo = get_object_or_404(Prestamo, id=prestamo_id)
    form = PrestamoForm(request.POST or None, instance=prestamo)
    if form.is_valid():
        form.save()
        messages.success(request, 'Préstamo actualizado.')
        return redirect('biblioteca:lista_prestamos')
    return render(request, 'biblioteca/formulario_prestamo.html', {'form': form})


@user_passes_test(solo_admin)
def eliminar_prestamo(request, prestamo_id):
    prestamo = get_object_or_404(Prestamo, id=prestamo_id)
    if request.method == 'POST':
        prestamo.delete()
        messages.success(request, 'Préstamo eliminado.')
        return redirect('biblioteca:lista_prestamos')
    return render(request, 'biblioteca/confirmar_eliminacion.html', {'objeto': prestamo, 'tipo': 'préstamo'})
