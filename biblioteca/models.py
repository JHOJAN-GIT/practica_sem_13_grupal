from django.db import models
from django.conf import settings
from django.utils import timezone

class Autor(models.Model):
    nombre = models.CharField(max_length=140)
    nacionalidad = models.CharField(max_length=80, blank=True)
    biografia = models.TextField(blank=True)
    def __str__(self): return self.nombre

class Libro(models.Model):
    isbn = models.CharField(max_length=20, unique=True)
    titulo = models.CharField(max_length=220)
    autor = models.ForeignKey(Autor, on_delete=models.PROTECT, related_name="libros")
    editorial = models.CharField(max_length=120, blank=True)
    anio = models.PositiveIntegerField()
    categoria = models.CharField(max_length=100)
    stock = models.PositiveIntegerField(default=0)
    ubicacion = models.CharField(max_length=100, blank=True)
    @property
    def disponible(self): return self.stock > 0
    def __str__(self): return self.titulo

class UsuarioBiblioteca(models.Model):
    TIPOS = [("estudiante","Estudiante"),("docente","Docente")]
    nombre = models.CharField(max_length=140)
    tipo = models.CharField(max_length=20, choices=TIPOS)
    carrera = models.CharField(max_length=120, blank=True)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=30, blank=True)
    def __str__(self): return self.nombre

class Prestamo(models.Model):
    ESTADOS = [("activo","Activo"),("devuelto","Devuelto"),("vencido","Vencido")]
    usuario = models.ForeignKey(UsuarioBiblioteca, on_delete=models.PROTECT, related_name="prestamos")
    libro = models.ForeignKey(Libro, on_delete=models.PROTECT, related_name="prestamos")
    fecha_prestamo = models.DateField(default=timezone.localdate)
    fecha_devolucion = models.DateField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default="activo")
    def __str__(self): return f"{self.usuario} - {self.libro}"
