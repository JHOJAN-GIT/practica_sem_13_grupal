from django.contrib import admin
from .models import Autor, Libro, UsuarioBiblioteca, Prestamo
admin.site.register([Autor, Libro, UsuarioBiblioteca, Prestamo])
