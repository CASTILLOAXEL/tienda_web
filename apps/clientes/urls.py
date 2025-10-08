from django.urls import path
from . import views

urlpatterns = [
    path('', views.clientes, name='clientes'),
    path('<int:id>/', views.clientes, name='editar_cliente'),
]
