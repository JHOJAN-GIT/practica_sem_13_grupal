from django.db import models
from django.conf import settings
from django.utils import timezone

class Categoria(models.Model):
    nombre=models.CharField(max_length=100,unique=True)
    descripcion=models.TextField(blank=True)
    imagen=models.URLField(blank=True)
    def __str__(self): return self.nombre

class Producto(models.Model):
    sku=models.CharField(max_length=30,unique=True)
    nombre=models.CharField(max_length=180)
    descripcion=models.TextField(blank=True)
    marca=models.CharField(max_length=100)
    categoria=models.ForeignKey(Categoria,on_delete=models.PROTECT,related_name="productos")
    precio=models.DecimalField(max_digits=10,decimal_places=2)
    stock=models.PositiveIntegerField(default=0)
    descuento=models.DecimalField(max_digits=5,decimal_places=2,default=0)
    imagenes=models.JSONField(default=list,blank=True)
    especificaciones=models.JSONField(default=dict,blank=True)
    fecha_creacion=models.DateTimeField(auto_now_add=True)
    @property
    def disponible(self): return self.stock>0
    @property
    def precio_con_descuento(self): return self.precio*(1-self.descuento/100)
    def __str__(self): return self.nombre

class Carrito(models.Model):
    usuario=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="carritos")
    activo=models.BooleanField(default=True)
    creado=models.DateTimeField(auto_now_add=True)
    @property
    def cantidad_items(self): return sum(i.cantidad for i in self.items.all())
    @property
    def total(self): return sum((i.producto.precio_con_descuento*i.cantidad for i in self.items.select_related("producto").all()), start=0)

class ItemCarrito(models.Model):
    carrito=models.ForeignKey(Carrito,on_delete=models.CASCADE,related_name="items")
    producto=models.ForeignKey(Producto,on_delete=models.PROTECT)
    cantidad=models.PositiveIntegerField(default=1)
    class Meta: unique_together=("carrito","producto")
    def clean(self):
        if self.cantidad>self.producto.stock: raise ValueError("La cantidad supera el stock disponible.")

class Orden(models.Model):
    ESTADOS=[("pendiente","Pendiente"),("pagada","Pagada"),("enviada","Enviada"),("entregada","Entregada"),("cancelada","Cancelada")]
    usuario=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name="ordenes")
    direccion_envio=models.CharField(max_length=240)
    metodo_pago=models.CharField(max_length=60)
    estado=models.CharField(max_length=20,choices=ESTADOS,default="pendiente")
    total=models.DecimalField(max_digits=12,decimal_places=2,default=0)
    fecha_creacion=models.DateTimeField(auto_now_add=True)
    numero_seguimiento=models.CharField(max_length=50,blank=True)
    def __str__(self): return f"Orden {self.pk}"

class ItemOrden(models.Model):
    orden=models.ForeignKey(Orden,on_delete=models.CASCADE,related_name="items")
    producto=models.ForeignKey(Producto,on_delete=models.PROTECT)
    nombre_snapshot=models.CharField(max_length=180)
    precio_snapshot=models.DecimalField(max_digits=10,decimal_places=2)
    cantidad=models.PositiveIntegerField()

class Resena(models.Model):
    usuario=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    producto=models.ForeignKey(Producto,on_delete=models.CASCADE,related_name="resenas")
    calificacion=models.PositiveSmallIntegerField()
    titulo=models.CharField(max_length=140)
    comentario=models.TextField(blank=True)
    fecha_creacion=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.producto} - {self.calificacion}"
