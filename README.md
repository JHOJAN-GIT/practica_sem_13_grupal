# MANU API HUB — Práctica Grupal Semana 13

Proyecto académico con dos servicios REST:
- Caso 1: Biblioteca universitaria.
- Caso 2: TecnoMarket Perú.

## Instalación (Windows PowerShell)
```powershell
py -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations biblioteca tecnomarket
python manage.py migrate
python populate_data.py
python manage.py createsuperuser
python manage.py check
python manage.py test
python manage.py runserver
```
Si `populate_data.py` crea el usuario `admin_demo`, sus credenciales iniciales son `admin_demo / Demo12345!`; cámbialas para cualquier uso fuera del entorno local.

## URLs
- Inicio: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- Swagger: http://127.0.0.1:8000/api/docs/
- ReDoc: http://127.0.0.1:8000/api/redoc/
- OpenAPI: http://127.0.0.1:8000/api/schema/
- Token: POST http://127.0.0.1:8000/api/token/

## Endpoints principales
### Biblioteca
- `/api/biblioteca/autores/`
- `/api/biblioteca/libros/`
- `/api/biblioteca/libros/disponibles/`
- `/api/biblioteca/usuarios/`
- `/api/biblioteca/prestamos/`
- `/api/biblioteca/prestamos/{id}/devolver/`
- `/api/biblioteca/prestamos/vencidos/`

Filtros/búsqueda/orden: `?categoria=ingenieria`, `?anio=2024`, `?search=algoritmos`, `?ordering=-anio`.

### TecnoMarket
- `/api/tienda/categorias/`
- `/api/tienda/productos/`
- `/api/tienda/productos/disponibles/`
- `/api/tienda/productos/{id}/resenas/`
- `/api/tienda/carrito/`, `/agregar/`, `/vaciar/`
- `/api/tienda/ordenes/`, `/mis-ordenes/`, `/{id}/cancelar/`
- `/api/tienda/resenas/`

## Autenticación
Token DRF: `POST /api/token/` con `username` y `password`. En Postman usar `Authorization: Token <token>`.
Para pruebas locales, `admin_demo` se crea con el script de población. Crear un superusuario propio para administración.

## Datos de prueba
El script `populate_data.py` crea autores, 50 libros, 10 usuarios de biblioteca, 30 préstamos, categorías, 100 productos, 20 clientes, órdenes y reseñas de demostración. Es idempotente para las claves únicas principales.

## Nota de implementación
Esta base sirve como paquete de práctica y requiere ejecutar migraciones y pruebas en el equipo local. Revisar los permisos y los flujos de compra/devolución según la rúbrica antes de publicar. No usar las credenciales de demostración en producción.
