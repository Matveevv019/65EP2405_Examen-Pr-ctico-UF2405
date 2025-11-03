# README.md
# Examen Práctico UF2405: Sistema de Coches de Segunda Mano

## Instrucciones de Instalación
1.  Clonar el repositorio.
2.  Instalar dependencias: `pip install -r requirements.txt` [cite: 253]
3.  Aplicar migraciones: `python manage.py makemigrations` y `python manage.py migrate`
4.  Crear superusuario: `python manage.py createsuperuser`
5.  Ejecutar el servidor: `python manage.py runserver` [cite: 250]

## Usuario Demo [cite: 254]
* **Usuario:** demo
* **Contraseña:** demo1234
*(Para vistas protegidas y acceso al Admin.)*

## Endpoints Clave
* **CRUD (CBV):** `/coches/`
* **Lista con filtros (FBV):** `/coches/list/fbv/`
* **API REST (List/Create):** `/coches/api/` (Acepta `GET` y `POST` con filtros de búsqueda/ordenación).