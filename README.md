# Tienda de Ropa — Proyecto Web (Flask)

Aplicación web de catálogo de indumentaria organizada por marcas, desarrollada como trabajo práctico universitario utilizando **Python**, **Flask**, **SQLite**, **SQLAlchemy** y **HTML/CSS**.

## Stack Tecnológico

* **Backend:** Python y Flask
* **Base de datos y ORM:** SQLite con Flask-SQLAlchemy
* **Frontend:** HTML5, motor de plantillas Jinja2 y CSS3
* **Control de versiones:** Git y GitHub

1. Clonar el repositorio
Abrí una terminal en la carpeta donde quieras guardar el proyecto y ejecutá:
git clone https://github.com/LazarteThiago01/ProyectoPaginaRopa.git

2. Crear y activar el entorno virtual
Creá un entorno virtual aislado para el proyecto:
python -m venv venv

3. Instalar las dependencias
pip install flask flask-sqlalchemy

## Estructura del Proyecto

```text
PaginaRopa/
├── app.py                # Configuración de Flask, rutas y lógica principal
├── models.py             # Modelos de base de datos (SQLAlchemy)
├── static/
│   ├── css/
│   │   └── styles.css    # Estilos de la aplicación
│   └── img/              # Imágenes de prendas y recursos estáticos
└── templates/
    ├── base.html         # Plantilla base (estructura común)
    ├── index.html        # Catálogo principal agrupado por marca
    ├── carrito.html        # Vista de productos en el carrito
    └── producto.html     # Detalle de cada prenda
1. Clonar el repositorio
