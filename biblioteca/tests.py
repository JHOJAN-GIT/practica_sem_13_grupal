from django.test import TestCase
from rest_framework.test import APIClient
from .models import Autor, Libro
class BibliotecaAPITests(TestCase):
    def setUp(self):
        self.client=APIClient()
        a=Autor.objects.create(nombre="Autor de prueba",nacionalidad="Peruana")
        Libro.objects.create(isbn="9780000000001",titulo="Introducción a las API",autor=a,anio=2024,categoria="ingenieria",stock=3)
    def test_listado_libros(self):
        r=self.client.get("/api/biblioteca/libros/")
        self.assertEqual(r.status_code,200)
    def test_filtro_categoria(self):
        r=self.client.get("/api/biblioteca/libros/?categoria=ingenieria")
        self.assertEqual(r.status_code,200)
    def test_disponibles_action(self):
        r=self.client.get("/api/biblioteca/libros/disponibles/")
        self.assertEqual(r.status_code,200)
