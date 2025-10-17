from django.shortcuts import render

from django.shortcuts import render, redirect, get_object_or_404

from .models import Producto, Categoria


def lista_productos(request):
    productos = Producto.objects.all()
    categorias = Categoria.objects.all() 
    return render(request, 'productos.html', {
        'productos': productos,
        'categorias': categorias
    })



def detalle_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    categorias = Categoria.objects.all()
    return render(request, 'detalle-producto.html', {
        'producto': producto,
        'categorias': categorias
    })



def productos_por_categoria(request, id_categoria):
    categoria = get_object_or_404(Categoria, id=id_categoria)
    productos = Producto.objects.filter(categoria=categoria)
    categorias = Categoria.objects.all()
    return render(request, 'categoria.html', {
        'categoria': categoria,
        'productos': productos,
        'categorias': categorias
    })

