from django.shortcuts import render

# Create your views here.
# from django.shortcuts import render, redirect
# from .models import Cliente
# from .forms import ClienteForm
#
# def clientes(request):
#     clientes = Cliente.objects.all()
#     form = ClienteForm(request.POST or None)
#     if request.method == 'POST' and form.is_valid():
#         form.save()
#         return redirect('clientes')
#     return render(request, 'clientes/clientes.html', {'form': form, 'clientes': clientes})
from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente
from .forms import ClienteForm

def clientes(request, id=None):
    clientes = Cliente.objects.all()

    if id:
        cliente = get_object_or_404(Cliente, id=id)
        form = ClienteForm(request.POST or None, instance=cliente)
        if request.method == 'POST' and form.is_valid():
            form.save()
            return redirect('clientes')
    else:
        form = ClienteForm(request.POST or None)
        if request.method == 'POST' and form.is_valid():
            form.save()
            return redirect('clientes')

    return render(request, 'clientes/clientes.html', {
        'form': form,
        'clientes': clientes,
        'id': id
    })
