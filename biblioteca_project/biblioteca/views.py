from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Autor, Libro, Prestamo
from .forms import AutorForm, LibroForm, PrestamoForm


def solo_admin(user):
    return user.is_staff or user.is_superuser


# ─── AUTORES ───────────────────────────────────────────────────────────────────

def autor_lista(request):
    autores = Autor.objects.all()
    return render(request, 'biblioteca/autor_lista.html', {'autores': autores})


@login_required
def autor_crear(request):
    form = AutorForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Autor creado correctamente.')
        return redirect('autor_lista')
    return render(request, 'biblioteca/form.html', {'form': form, 'titulo': 'Nuevo Autor'})


@login_required
def autor_editar(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    form = AutorForm(request.POST or None, instance=autor)
    if form.is_valid():
        form.save()
        messages.success(request, 'Autor actualizado.')
        return redirect('autor_lista')
    return render(request, 'biblioteca/form.html', {'form': form, 'titulo': 'Editar Autor'})


@user_passes_test(solo_admin)
def autor_eliminar(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == 'POST':
        autor.delete()
        messages.success(request, 'Autor eliminado.')
        return redirect('autor_lista')
    return render(request, 'biblioteca/confirmar_eliminar.html', {'objeto': autor, 'tipo': 'autor'})


# ─── LIBROS ────────────────────────────────────────────────────────────────────

def libro_lista(request):
    libros = Libro.objects.select_related('autor').all()
    return render(request, 'biblioteca/libro_lista.html', {'libros': libros})


@login_required
def libro_crear(request):
    form = LibroForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Libro creado correctamente.')
        return redirect('libro_lista')
    return render(request, 'biblioteca/form.html', {'form': form, 'titulo': 'Nuevo Libro'})


@login_required
def libro_editar(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    form = LibroForm(request.POST or None, instance=libro)
    if form.is_valid():
        form.save()
        messages.success(request, 'Libro actualizado.')
        return redirect('libro_lista')
    return render(request, 'biblioteca/form.html', {'form': form, 'titulo': 'Editar Libro'})


@user_passes_test(solo_admin)
def libro_eliminar(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == 'POST':
        libro.delete()
        messages.success(request, 'Libro eliminado.')
        return redirect('libro_lista')
    return render(request, 'biblioteca/confirmar_eliminar.html', {'objeto': libro, 'tipo': 'libro'})


# ─── PRÉSTAMOS ─────────────────────────────────────────────────────────────────

def prestamo_lista(request):
    prestamos = Prestamo.objects.select_related('libro').all()
    return render(request, 'biblioteca/prestamo_lista.html', {'prestamos': prestamos})


@login_required
def prestamo_crear(request):
    form = PrestamoForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Préstamo registrado.')
        return redirect('prestamo_lista')
    return render(request, 'biblioteca/form.html', {'form': form, 'titulo': 'Nuevo Préstamo'})


@login_required
def prestamo_editar(request, pk):
    prestamo = get_object_or_404(Prestamo, pk=pk)
    form = PrestamoForm(request.POST or None, instance=prestamo)
    if form.is_valid():
        form.save()
        messages.success(request, 'Préstamo actualizado.')
        return redirect('prestamo_lista')
    return render(request, 'biblioteca/form.html', {'form': form, 'titulo': 'Editar Préstamo'})


@user_passes_test(solo_admin)
def prestamo_eliminar(request, pk):
    prestamo = get_object_or_404(Prestamo, pk=pk)
    if request.method == 'POST':
        prestamo.delete()
        messages.success(request, 'Préstamo eliminado.')
        return redirect('prestamo_lista')
    return render(request, 'biblioteca/confirmar_eliminar.html', {'objeto': prestamo, 'tipo': 'préstamo'})
