#!/usr/bin/env bash
# Salir inmediatamente si algún comando falla
set -o errexit

# 1. Instalar las librerías
pip install -r requirements.txt

# 2. Recolectar archivos estáticos (CSS/JS) sin pedir confirmación
python manage.py collectstatic --no-input

# 3. Aplicar las migraciones a la nueva base de datos de producción
python manage.py migrate

# 4. Crear un superusuario de administración si no existe
python manage.py createsuperuser --no-input || true