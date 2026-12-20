# Script inicial para crear un administrador de forma controlada.
# El registro público de main.py SIEMPRE crea clientes; los administradores solo se crean aquí.
#
# Uso 1 (interactivo):      python crear_admin.py
# Uso 2 (variables de entorno, PowerShell):
#   $env:ADMIN_NOMBRE="Byron"; $env:ADMIN_EMAIL="admin@viajes.cl"; $env:ADMIN_PASSWORD="Clave1234"
#   python crear_admin.py
# La contraseña nunca se escribe en el código ni se sube a GitHub.

import getpass
import os

from db import inicializar_bd
from seguridad import ErrorValidacion
from servicios import AuthService


def main():
    inicializar_bd()
    nombre = os.environ.get("ADMIN_NOMBRE") or input("Nombre del administrador: ")
    email = os.environ.get("ADMIN_EMAIL") or input("Correo del administrador: ")
    password = os.environ.get("ADMIN_PASSWORD") or getpass.getpass("Contraseña del administrador: ")
    try:
        AuthService().crear_administrador(nombre, email, password)
        print(f"Administrador '{email}' creado correctamente.")
    except ErrorValidacion as e:
        print(f"⚠ {e}")


if __name__ == "__main__":
    main()
