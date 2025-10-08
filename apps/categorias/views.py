from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Categoria
from .forms import CategoriaForm

def categorias(request):
    categorias = Categoria.objects.all()
    form = CategoriaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('categorias')
    return render(request, 'categorias/categorias.html', {'form': form, 'categorias': categorias})
