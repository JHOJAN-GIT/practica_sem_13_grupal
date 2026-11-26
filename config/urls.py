from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from biblioteca.views import AutorViewSet, LibroViewSet, UsuarioBibliotecaViewSet, PrestamoViewSet
from tecnomarket.views import CategoriaViewSet, ProductoViewSet, CarritoViewSet, OrdenViewSet, ResenaViewSet
from django.views.generic import TemplateView

router = DefaultRouter()
router.register("biblioteca/autores", AutorViewSet)
router.register("biblioteca/libros", LibroViewSet)
router.register("biblioteca/usuarios", UsuarioBibliotecaViewSet)
router.register("biblioteca/prestamos", PrestamoViewSet)
router.register("tienda/categorias", CategoriaViewSet)
router.register("tienda/productos", ProductoViewSet)
router.register("tienda/carrito", CarritoViewSet, basename="carrito")
router.register("tienda/ordenes", OrdenViewSet, basename="orden")
router.register("tienda/resenas", ResenaViewSet)
urlpatterns = [
    path("", TemplateView.as_view(template_name="index.html"), name="inicio"),
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api/token/", obtain_auth_token, name="api_token_auth"),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]
