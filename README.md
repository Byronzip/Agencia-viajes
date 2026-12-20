# Viajes Aventura

Sistema de gestión para una agencia de viajes (TI3021 Programación Orientada a Objeto Seguro, INACAP).
Equipo: Byron Ulloa · Camilo Sáez · Joaquín Mellado

Aplicación de consola en Python para gestionar destinos, paquetes turísticos y reservas, con autenticación segura (bcrypt) y persistencia en SQLite.

## Cómo ejecutarlo

```powershell
cd viajes_aventura
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 1. Crear el administrador (una sola vez)
python crear_admin.py

# 2. Ejecutar el sistema
python main.py
```

El registro público del menú siempre crea **clientes**. Los administradores solo se crean con `crear_admin.py`, que pide los datos por consola o los lee de variables de entorno:

```powershell
$env:ADMIN_NOMBRE="Nombre"; $env:ADMIN_EMAIL="admin@correo.cl"; $env:ADMIN_PASSWORD="Clave1234"
python crear_admin.py
```

## Estructura

| Archivo | Responsabilidad |
| --- | --- |
| `main.py` | Menús por consola según el rol |
| `crear_admin.py` | Script inicial para crear administradores |
| `servicios.py` | Lógica de negocio y consultas SQL parametrizadas |
| `modelos.py` | Clases POO: `Usuario` (abstracta) → `Cliente` / `Administrador`, `Destino`, `Paquete`, `Reserva` |
| `seguridad.py` | Hash bcrypt, validaciones y parámetros de bloqueo |
| `db.py` | Conexión SQLite, transacciones, tablas y migración |

## Seguridad

- Contraseñas guardadas como hash bcrypt con salt.
- Bloqueo temporal de la cuenta (5 minutos) tras 3 intentos fallidos.
- Consultas SQL parametrizadas contra inyección SQL.
- Reservas en una sola transacción (`BEGIN IMMEDIATE`) para evitar sobreventa.
- Control de acceso por rol con herencia de clases.

## Documentación

En `docs/`: requerimientos, modelado UML/BPMN, planificación ágil, diagramas en draw.io y la [bitácora de uso de IA](docs/bitacora_ia.md).
