from decimal import Decimal
from django.db import transaction
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from .models import Categoria, Producto, Carrito, ItemCarrito, Orden, ItemOrden, Resena
from .serializers import CategoriaSerializer, ProductoSerializer, CarritoSerializer, OrdenSerializer, ResenaSerializer
from .permissions import EsPropietarioOAdmin

class CategoriaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset=Categoria.objects.all()
    serializer_class=CategoriaSerializer

class ProductoViewSet(viewsets.ModelViewSet):
    queryset=Producto.objects.select_related("categoria").all()
    serializer_class=ProductoSerializer
    permission_classes=[permissions.IsAuthenticatedOrReadOnly]
    filterset_fields=["categoria__nombre","marca"]
    search_fields=["nombre","descripcion","marca","sku"]
    ordering_fields=["precio","fecha_creacion","nombre","stock"]
    @action(detail=False,methods=["get"])
    def disponibles(self,request):
        qs=self.filter_queryset(self.get_queryset()).filter(stock__gt=0)
        return Response(self.get_serializer(qs,many=True).data)
    @action(detail=True,methods=["get"])
    def resenas(self,request,pk=None):
        p=self.get_object()
        return Response(ResenaSerializer(p.resenas.all(),many=True).data)

class CarritoViewSet(viewsets.ViewSet):
    permission_classes=[permissions.IsAuthenticated]
    def list(self,request):
        carrito=Carrito.objects.filter(usuario=request.user,activo=True).first()
        if not carrito: carrito=Carrito.objects.create(usuario=request.user)
        return Response(CarritoSerializer(carrito).data)
    @action(detail=False,methods=["post"])
    def agregar(self,request):
        carrito,_=Carrito.objects.get_or_create(usuario=request.user,activo=True)
        producto_id=request.data.get("producto")
        cantidad=int(request.data.get("cantidad",1))
        try: producto=Producto.objects.get(pk=producto_id)
        except Producto.DoesNotExist: raise ValidationError("Producto no encontrado.")
        if cantidad<1 or cantidad>producto.stock: raise ValidationError("Cantidad fuera del stock disponible.")
        item,_=ItemCarrito.objects.get_or_create(carrito=carrito,producto=producto,defaults={"cantidad":cantidad})
        if item.cantidad!=cantidad and not item.pk: item.cantidad=cantidad; item.save()
        return Response(CarritoSerializer(carrito).data,status=201)
    @action(detail=False,methods=["post"])
    def vaciar(self,request):
        Carrito.objects.filter(usuario=request.user,activo=True).delete()
        return Response({"mensaje":"Carrito vacío."})

class OrdenViewSet(viewsets.ModelViewSet):
    serializer_class=OrdenSerializer
    permission_classes=[permissions.IsAuthenticated,EsPropietarioOAdmin]
    def get_queryset(self):
        qs=Orden.objects.prefetch_related("items")
        return qs if self.request.user.is_staff else qs.filter(usuario=self.request.user)
    def perform_create(self,serializer):
        serializer.save(usuario=self.request.user)
    @action(detail=False,methods=["get"],url_path="mis-ordenes")
    def mis_ordenes(self,request):
        return Response(self.get_serializer(self.get_queryset(),many=True).data)
    @action(detail=True,methods=["post"])
    def cancelar(self,request,pk=None):
        orden=self.get_object()
        if orden.estado!="pendiente": raise ValidationError("Solo se cancelan órdenes pendientes.")
        orden.estado="cancelada"; orden.save(update_fields=["estado"])
        return Response({"mensaje":"Orden cancelada."})

class ResenaViewSet(viewsets.ModelViewSet):
    queryset=Resena.objects.select_related("producto","usuario").all()
    serializer_class=ResenaSerializer
    permission_classes=[permissions.IsAuthenticatedOrReadOnly]
    filterset_fields=["producto","calificacion"]
    ordering_fields=["fecha_creacion","calificacion"]
    def perform_create(self,serializer): serializer.save(usuario=self.request.user)
