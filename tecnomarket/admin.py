from django.contrib import admin
from .models import Categoria, Producto, Carrito, ItemCarrito, Orden, ItemOrden, Resena
admin.site.register([Categoria,Producto,Carrito,ItemCarrito,Orden,ItemOrden,Resena])
