from django.urls import path
from . import views

urlpatterns = [
    path('', views.productos, name='productos'),
    path('<int:id>/', views.productos, name='editar_producto'),
]
