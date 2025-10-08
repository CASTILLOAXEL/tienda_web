from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Cliente
from .forms import ClienteForm

def clientes(request):
    clientes = Cliente.objects.all()
    form = ClienteForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('clientes')
    return render(request, 'clientes/clientes.html', {'form': form, 'clientes': clientes})
