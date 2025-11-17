from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html', {
        'titulo': 'Bienvenido a mi proyecto Django'
    })
from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html', {
        'titulo': 'Bienvenido a mi proyecto Django'
    })


# Create your views here.
