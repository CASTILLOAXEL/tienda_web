from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Producto
from .forms import ProductoForm

def productos(request):
    productos = Producto.objects.all()
    form = ProductoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('productos')
    return render(request, 'productos/productos.html', {'form': form, 'productos': productos})
