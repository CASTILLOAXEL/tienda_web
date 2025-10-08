from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def creditos(request):
    return render(request, 'creditos/creditos.html')
