from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser, IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import F
from .models import Autor, Libro, UsuarioBiblioteca, Prestamo
from .serializers import AutorSerializer, LibroSerializer, UsuarioBibliotecaSerializer, PrestamoSerializer
from .permissions import PuedeCrearPrestamo

class AutorViewSet(viewsets.ModelViewSet):
    queryset=Autor.objects.all()
    serializer_class=AutorSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]
    search_fields=["nombre","nacionalidad"]

class LibroViewSet(viewsets.ModelViewSet):
    queryset=Libro.objects.select_related("autor").all()
    serializer_class=LibroSerializer
    permission_classes=[IsAuthenticatedOrReadOnly]
    filterset_fields=["categoria","anio"]
    search_fields=["titulo","autor__nombre","isbn"]
    ordering_fields=["anio","titulo","stock"]
    @action(detail=False, methods=["get"], url_path="disponibles")
    def disponibles(self,request):
        qs=self.filter_queryset(self.get_queryset()).filter(stock__gt=0)
        page=self.paginate_queryset(qs)
        if page is not None: return self.get_paginated_response(self.get_serializer(page,many=True).data)
        return Response(self.get_serializer(qs,many=True).data)

class UsuarioBibliotecaViewSet(viewsets.ModelViewSet):
    queryset=UsuarioBiblioteca.objects.all()
    serializer_class=UsuarioBibliotecaSerializer
    permission_classes=[IsAdminUser]
    search_fields=["nombre","email","carrera"]

class PrestamoViewSet(viewsets.ModelViewSet):
    queryset=Prestamo.objects.select_related("usuario","libro").all()
    serializer_class=PrestamoSerializer
    permission_classes=[PuedeCrearPrestamo]
    filterset_fields=["estado","usuario","libro"]
    @action(detail=True, methods=["post"])
    def devolver(self,request,pk=None):
        prestamo=self.get_object()
        prestamo.estado="devuelto"; prestamo.save(update_fields=["estado"])
        if prestamo.libro_id: 
            prestamo.libro.stock += 1; prestamo.libro.save(update_fields=["stock"])
        return Response({"mensaje":"Préstamo registrado como devuelto","estado":prestamo.estado})
    @action(detail=False, methods=["get"])
    def vencidos(self,request):
        qs=self.get_queryset().filter(fecha_devolucion__lt=__import__("django").utils.timezone.localdate(),estado="activo")
        return Response(self.get_serializer(qs,many=True).data)
