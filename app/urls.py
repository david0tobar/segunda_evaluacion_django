from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_productos, name='lista-productos'),
    path('producto/<int:pk>/', views.detalle_producto, name='detalle-producto'),
    path('categoria/<int:id_categoria>/', views.productos_por_categoria, name='productos-por-categoria'),
]
