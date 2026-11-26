from django.test import TestCase
from rest_framework.test import APIClient
from .models import Categoria,Producto
class TecnoMarketAPITests(TestCase):
    def setUp(self):
        self.client=APIClient()
        c=Categoria.objects.create(nombre="Laptops")
        Producto.objects.create(sku="TEST-001",nombre="Laptop de prueba",marca="Dell",categoria=c,precio="2500.00",stock=4)
    def test_catalogo_publico(self):
        r=self.client.get("/api/tienda/productos/")
        self.assertEqual(r.status_code,200)
    def test_busqueda_catalogo(self):
        r=self.client.get("/api/tienda/productos/?search=Laptop")
        self.assertEqual(r.status_code,200)
