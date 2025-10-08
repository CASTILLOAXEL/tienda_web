from django.urls import path
from . import views

urlpatterns = [
    path('', views.categorias, name='categorias'),
    path('<int:id>/', views.categorias, name='editar_categoria'),
]
