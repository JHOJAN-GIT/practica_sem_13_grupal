import os, django, random
from datetime import timedelta
from decimal import Decimal
os.environ.setdefault("DJANGO_SETTINGS_MODULE","config.settings")
django.setup()
from django.contrib.auth import get_user_model
from django.utils import timezone
from biblioteca.models import Autor, Libro, UsuarioBiblioteca, Prestamo
from tecnomarket.models import Categoria, Producto, Orden, ItemOrden, Resena

User=get_user_model()
admin,_=User.objects.get_or_create(username="admin_demo",defaults={"email":"admin@example.com","is_staff":True,"is_superuser":True})
admin.set_password("Demo12345!"); admin.save()
autores=[]
for i in range(1,11):
    a,_=Autor.objects.get_or_create(nombre=f"Autor Universitario {i}",defaults={"nacionalidad":"Peruana","biografia":"Investigador y autor académico."})
    autores.append(a)
categorias=["ingenieria","ciencias","humanidades","investigacion","tecnologia"]
for i in range(1,51):
    Libro.objects.get_or_create(isbn=f"978612000{i:04d}",defaults={"titulo":f"Libro académico {i:02d}","autor":autores[(i-1)%len(autores)],"editorial":"Editorial Universitaria","anio":2018+i%9,"categoria":categorias[i%5],"stock":i%8,"ubicacion":f"Estante {i%10+1} - Piso 2"})
usuarios=[]
for i in range(1,11):
    u,_=UsuarioBiblioteca.objects.get_or_create(email=f"lector{i}@demo.pe",defaults={"nombre":f"Usuario Biblioteca {i}","tipo":"estudiante" if i%2 else "docente","carrera":"Ingeniería de Sistemas"})
    usuarios.append(u)
for i in range(1,31):
    Prestamo.objects.get_or_create(usuario=usuarios[(i-1)%10],libro=Libro.objects.order_by("id")[i%50],fecha_devolucion=timezone.localdate()+timedelta(days=(i%20)-5),defaults={"estado":"activo" if i%3 else "devuelto"})
cats=[]
for name in ["Laptops","Smartphones","Componentes","Accesorios","Monitores"]:
    c,_=Categoria.objects.get_or_create(nombre=name,defaults={"descripcion":f"Categoría {name} de TecnoMarket."})
    cats.append(c)
productos=[]
for i in range(1,101):
    p,_=Producto.objects.get_or_create(sku=f"TM-{i:04d}",defaults={"nombre":f"Producto tecnológico {i:03d}","descripcion":"Producto de demostración para catálogo y pruebas API.","marca":["Dell","Lenovo","HP","Asus","Samsung"][i%5],"categoria":cats[i%5],"precio":Decimal(300+i*17),"stock":i%30,"descuento":Decimal(i%20),"imagenes":[],"especificaciones":{"garantia":"12 meses","origen":"Perú"}})
    productos.append(p)
clientes=[]
for i in range(1,21):
    user,_=User.objects.get_or_create(username=f"cliente{i:02d}",defaults={"email":f"cliente{i:02d}@demo.pe"})
    user.set_password("Demo12345!"); user.save()
    clientes.append(user)
for i in range(1,51):
    user=clientes[(i-1)%len(clientes)]
    orden,_=Orden.objects.get_or_create(usuario=user,direccion_envio=f"Dirección de prueba {i}, Perú",metodo_pago="Transferencia",defaults={"estado":["pendiente","pagada","enviada","entregada"][i%4],"total":Decimal(500+i*25)})
    if not orden.items.exists():
        p=productos[(i-1)%len(productos)]
        ItemOrden.objects.create(orden=orden,producto=p,nombre_snapshot=p.nombre,precio_snapshot=p.precio,cantidad=1)
for i in range(1,51):
    user=User.objects.get(username=f"cliente{(i-1)%20+1:02d}")
    p=productos[(i-1)%len(productos)]
    Resena.objects.get_or_create(usuario=user,producto=p,defaults={"calificacion":i%5+1,"titulo":f"Reseña {i}","comentario":"Opinión de prueba del producto."})
print("Datos generados: 50 libros, 10 usuarios de biblioteca, 30 préstamos, 100 productos, 20 clientes, 50 órdenes y 50 reseñas.")
print("Admin demo: admin_demo / Demo12345!")
