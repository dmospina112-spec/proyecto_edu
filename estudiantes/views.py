from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Estudiante
from .forms import EstudianteForm

def lista_estudiantes(request):
    estudiantes_list = Estudiante.objects.all().order_by('nombre')
    paginator = Paginator(estudiantes_list, 10)  # 10 estudiantes por página
    page = request.GET.get('page', 1)
    try:
        estudiantes = paginator.page(page)
    except (PageNotAnInteger, EmptyPage):
        estudiantes = paginator.page(1)
    return render(request, 'estudiantes/estudiante_list.html', {'estudiantes': estudiantes})

def create_estudiante(request):
    form = EstudianteForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('estudiantes:lista')
    return render(request, 'estudiantes/estudiante_form.html', {'form': form})

def edit_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    form = EstudianteForm(request.POST or None, instance=estudiante)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('estudiantes:lista')
    return render(request, 'estudiantes/estudiante_form.html', {'form': form})

def delete_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        estudiante.delete()
        return redirect('estudiantes:lista')
    return render(request, 'estudiantes/estudiante_confirm_delete.html', {'estudiante': estudiante})

def inicio(request):
    """Vista para la página de inicio del módulo de estudiantes."""
    context = {
        'titulo': 'Gestión de Estudiantes',
        'descripcion': 'Sistema para registrar, editar y administrar estudiantes por grado y grupo.',
    }
    return render(request, 'base.html', context)
def inicio(request):
    return render(request, 'estudiantes/inicio.html')