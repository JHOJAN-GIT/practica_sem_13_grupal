from rest_framework import serializers
from rest_framework.reverse import reverse
from django.utils import timezone
from .models import Autor, Libro, UsuarioBiblioteca, Prestamo

class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = ["id","nombre","nacionalidad","biografia"]

class LibroSerializer(serializers.HyperlinkedModelSerializer):
    autor_detalle = AutorSerializer(source="autor", read_only=True)
    disponible = serializers.BooleanField(read_only=True)
    url_detalle = serializers.SerializerMethodField()
    class Meta:
        model = Libro
        fields = ["url","id","isbn","titulo","autor","autor_detalle","editorial","anio",
                  "categoria","stock","disponible","ubicacion","url_detalle"]
        extra_kwargs = {"url":{"view_name":"libro-detail","lookup_field":"pk"}}
    def get_url_detalle(self,obj):
        request = self.context.get("request")
        return reverse("libro-detail", kwargs={"pk":obj.pk}, request=request) if request else f"/api/biblioteca/libros/{obj.pk}/"

class UsuarioBibliotecaSerializer(serializers.ModelSerializer):
    prestamos_activos = serializers.SerializerMethodField()
    class Meta:
        model = UsuarioBiblioteca
        fields = ["id","nombre","tipo","carrera","email","telefono","prestamos_activos"]
        read_only_fields = ["prestamos_activos"]
    def get_prestamos_activos(self,obj): return obj.prestamos.filter(estado="activo").count()

class PrestamoSerializer(serializers.ModelSerializer):
    dias_restantes = serializers.SerializerMethodField()
    multa = serializers.SerializerMethodField()
    class Meta:
        model = Prestamo
        fields = ["id","usuario","libro","fecha_prestamo","fecha_devolucion","estado","dias_restantes","multa"]
    def validate(self,attrs):
        usuario = attrs.get("usuario", getattr(self.instance,"usuario",None))
        libro = attrs.get("libro", getattr(self.instance,"libro",None))
        if usuario and usuario.prestamos.filter(estado="activo").exclude(pk=getattr(self.instance,"pk",None)).count() >= 5:
            raise serializers.ValidationError("El usuario no puede superar cinco préstamos activos.")
        if libro and libro.stock < 1:
            raise serializers.ValidationError("El libro no tiene stock disponible.")
        return attrs
    def get_dias_restantes(self,obj): return (obj.fecha_devolucion-timezone.localdate()).days
    def get_multa(self,obj):
        atraso=max(0,(timezone.localdate()-obj.fecha_devolucion).days) if obj.estado in ("activo","vencido") else 0
        return f"S/ {atraso*2:.2f}"
