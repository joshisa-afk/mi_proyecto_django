# Proyecto Django - Mi primer sitio

## Descripción
Este proyecto es una práctica básica con Django donde se configura un entorno virtual, se crea un proyecto y una aplicación llamada `principal`. Incluye una vista de inicio y, opcionalmente, una vista "Acerca de" usando un template con Tailwind CSS.

## Requisitos
- Python 3.x
- pip
- Django (instalado mediante `pip`)

## Instalación y ejecución

```bash
# 1. Clonar el repositorio
git clone https://github.com/joshisa-afk/mi_proyecto_django.git
cd mi_proyecto

# 2. Crear y activar el entorno virtual
python -m venv venv
venv\Scripts\activate   # En Windows
# source venv/bin/activate  # En Linux/Mac

# 3. Instalar dependencias
pip install django

# 4. Ejecutar el servidor
python manage.py runserver
