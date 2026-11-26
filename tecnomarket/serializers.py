from rest_framework import serializers
from .models import Categoria, Producto, Carrito, ItemCarrito, Orden, ItemOrden, Resena

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta: model=Categoria; fields="__all__"
class ProductoSerializer(serializers.ModelSerializer):
    categoria_detalle=CategoriaSerializer(source="categoria",read_only=True)
    disponible=serializers.BooleanField(read_only=True)
    precio_con_descuento=serializers.DecimalField(max_digits=10,decimal_places=2,read_only=True)
    rating_promedio=serializers.SerializerMethodField()
    class Meta:
        model=Producto
        fields=["id","sku","nombre","descripcion","marca","categoria","categoria_detalle","precio","descuento","precio_con_descuento","rating_promedio","stock","disponible","imagenes","especificaciones","fecha_creacion"]
        read_only_fields=["fecha_creacion"]
    def get_rating_promedio(self,obj):
        vals=list(obj.resenas.values_list("calificacion",flat=True))
        return round(sum(vals)/len(vals),2) if vals else None
    def validate_sku(self,value): return value.strip().upper()
class ItemCarritoSerializer(serializers.ModelSerializer):
    class Meta: model=ItemCarrito; fields=["id","producto","cantidad"]
    def validate(self,attrs):
        if attrs["cantidad"]>attrs["producto"].stock: raise serializers.ValidationError("Cantidad superior al stock disponible.")
        return attrs
class CarritoSerializer(serializers.ModelSerializer):
    items=ItemCarritoSerializer(many=True,read_only=True)
    cantidad_items=serializers.IntegerField(read_only=True)
    class Meta: model=Carrito; fields=["id","activo","items","cantidad_items","creado"]
class ItemOrdenSerializer(serializers.ModelSerializer):
    class Meta: model=ItemOrden; fields=["producto","nombre_snapshot","precio_snapshot","cantidad"]
class OrdenSerializer(serializers.ModelSerializer):
    items=ItemOrdenSerializer(many=True,read_only=True)
    class Meta: model=Orden; fields=["id","usuario","items","direccion_envio","metodo_pago","estado","total","fecha_creacion","numero_seguimiento"]
    read_only_fields=["usuario","total","fecha_creacion","numero_seguimiento"]
class ResenaSerializer(serializers.ModelSerializer):
    es_compra_verificada=serializers.SerializerMethodField()
    class Meta: model=Resena; fields=["id","usuario","producto","calificacion","titulo","comentario","fecha_creacion","es_compra_verificada"]
    read_only_fields=["usuario","fecha_creacion","es_compra_verificada"]
    def validate_calificacion(self,value):
        if not 1<=value<=5: raise serializers.ValidationError("La calificación debe estar entre 1 y 5.")
        return value
    def get_es_compra_verificada(self,obj):
        return obj.usuario.ordenes.filter(items__producto=obj.producto,estado__in=["pagada","enviada","entregada"]).exists()
