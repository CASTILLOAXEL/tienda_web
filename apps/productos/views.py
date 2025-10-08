from django.shortcuts import render

# Create your views here.
# from django.shortcuts import render, redirect
# from .models import Producto
# from .forms import ProductoForm
#
# def productos(request):
#     productos = Producto.objects.all()
#     form = ProductoForm(request.POST or None)
#     if request.method == 'POST' and form.is_valid():
#         form.save()
#         return redirect('productos')
#     return render(request, 'productos/productos.html', {'form': form, 'productos': productos})
from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto
from .forms import ProductoForm
from apps.categorias.models import Categoria

def productos(request, id=None):
    productos = Producto.objects.all()

    if id:
        producto = get_object_or_404(Producto, id=id)
        form = ProductoForm(request.POST or None, instance=producto)
        if request.method == 'POST' and form.is_valid():
            form.save()
            return redirect('productos')
    else:
        form = ProductoForm(request.POST or None)
        if request.method == 'POST' and form.is_valid():
            form.save()
            return redirect('productos')

    return render(request, 'productos/productos.html', {
        'form': form,
        'productos': productos,
        'id': id
    })
