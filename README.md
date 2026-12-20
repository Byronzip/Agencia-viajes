# Viajes Aventura

Sistema de gestión para una agencia de viajes, desarrollado en **Python** como proyecto de la Evaluación Sumativa 4 de *TI3021 Programación Orientada a Objeto Seguro*.

Permite administrar **destinos**, **paquetes turísticos** y **reservas de clientes**, con autenticación de usuarios, contraseñas protegidas con bcrypt y persistencia de datos en SQLite.

**Equipo:** Camilo Saez · Byron Ulloa · Joaquín Mellado

---

## Características

- Registro e inicio de sesión de usuarios con contraseñas cifradas (bcrypt).
- Dos roles: **admin** (gestiona destinos y paquetes) y **cliente** (reserva y consulta su historial).
- CRUD de destinos turísticos.
- Creación de paquetes que combinan varios destinos, con fechas, cupos y costo calculado automáticamente.
- Reservas con control de cupos disponibles e historial por usuario.
- Validación de todos los datos ingresados y consultas SQL parametrizadas (prevención de inyección SQL).
- Límite de 3 intentos fallidos de inicio de sesión.

## Tecnologías

| Tecnología | Uso |
|---|---|
| Python 3.10 o superior | Lenguaje principal |
| SQLite (incluida en Python) | Base de datos y persistencia |
| bcrypt (PyPI) | Hash seguro de contraseñas |

## Estructura del proyecto

```
viajes_aventura/
├── main.py            # Menús e interacción con el usuario
├── modelos.py         # Clases del dominio (Usuario, Destino, Paquete, Reserva)
├── db.py              # Conexión y creación de tablas SQLite
├── seguridad.py       # Validaciones y manejo de contraseñas
├── servicios.py       # Lógica de negocio y CRUD
├── requirements.txt   # Dependencias
├── .gitignore
└── README.md
```

---

## Requisitos previos

1. **Python 3.10 o superior.** Para comprobar la versión instalada:

   ```bash
   python --version
   ```

   Si no lo tienes, descárgalo desde [python.org](https://www.python.org/downloads/). En Windows, marca la casilla **"Add Python to PATH"** durante la instalación.

2. **Git** (para clonar el repositorio): [git-scm.com](https://git-scm.com/downloads)
3. **Visual Studio Code** (recomendado): [code.visualstudio.com](https://code.visualstudio.com/)

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/USUARIO/viajes_aventura.git
cd viajes_aventura
```

> Reemplaza la URL por la del repositorio del equipo. Si usas GitKraken, también puedes clonarlo desde *File > Clone Repo*.

### 2. Crear el entorno virtual

**Windows (PowerShell o CMD):**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

Cuando el entorno esté activo, verás `(venv)` al inicio de la línea de la terminal.

> **Windows y PowerShell:** si aparece un error de permisos al activar el entorno, ejecuta una vez
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y vuelve a intentar.

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

Esto instala `bcrypt`. Si el archivo `requirements.txt` no existe, instálalo directamente:

```bash
pip install bcrypt
```

### 4. Ejecutar el programa

```bash
python main.py
```

Ejecútalo desde la **terminal integrada de VS Code** o desde una terminal normal. En la consola de depuración la contraseña no se podrá ingresar, porque `getpass` requiere una terminal real.

La base de datos `viajes_aventura.db` se crea automáticamente la primera vez que se ejecuta el programa.

---

## Primeros pasos de uso

1. En el menú inicial elige **2. Registrarse** y crea tu cuenta.
   - **El primer usuario registrado queda como administrador.** Los siguientes serán clientes.
   - La contraseña debe tener mínimo 8 caracteres, una mayúscula y un número.
2. Elige **1. Iniciar sesión**.
3. Como **administrador**:
   - Opción **4** para gestionar destinos (listar, crear, modificar, eliminar).
   - Opción **5** para crear un paquete combinando destinos (las fechas se escriben como `AAAA-MM-DD`).
4. Como **cliente** (o administrador):
   - Opción **1** para ver los paquetes y sus cupos disponibles.
   - Opción **2** para reservar un paquete.
   - Opción **3** para ver tu historial de reservas.

### Flujo de prueba sugerido

1. Registra un usuario administrador.
2. Crea dos o tres destinos con su costo.
3. Crea un paquete con esos destinos.
4. Cierra sesión, registra un segundo usuario (cliente) e inicia sesión con él.
5. Reserva el paquete y revisa el historial.

---

## Solución de problemas

| Problema | Solución |
|---|---|
| `python` no se reconoce como comando | Reinstala Python marcando "Add Python to PATH", o prueba con `py` (Windows) o `python3` (macOS/Linux). |
| `ModuleNotFoundError: No module named 'bcrypt'` | El entorno virtual no está activo o faltan las dependencias. Actívalo y ejecuta `pip install -r requirements.txt`. |
| `ModuleNotFoundError: No module named 'db'` (u otro archivo) | Ejecuta `python main.py` desde dentro de la carpeta del proyecto, donde están todos los `.py`. |
| La contraseña no se puede escribir o falla `getpass` | Usa la terminal integrada de VS Code, no la consola de depuración. |
| Quiero reiniciar los datos | Cierra el programa y borra el archivo `viajes_aventura.db`. Se creará vacío al volver a ejecutarlo. |
| Olvidé la cuenta de administrador | Borra `viajes_aventura.db` para empezar de nuevo; el primer usuario que se registre volverá a ser admin. |

---

## Trabajo en equipo con Git

El repositorio se trabaja con ramas por funcionalidad y Pull Requests:

```bash
git checkout -b feature/nombre-de-la-funcionalidad
git add .
git commit -m "Descripción clara del cambio"
git push -u origin feature/nombre-de-la-funcionalidad
```

Luego se abre un Pull Request hacia `main` y otro integrante lo revisa antes de fusionarlo.

El archivo `.gitignore` excluye el entorno virtual (`venv/`), la base de datos (`*.db`), los archivos `.env` y `__pycache__/`, de modo que no se suban datos sensibles ni archivos generados.

---

## Seguridad

- Las contraseñas se guardan como hash con **bcrypt** (con salt), nunca en texto plano.
- Todas las consultas SQL usan parámetros (`?`) para evitar inyección SQL.
- Se validan correos, contraseñas, montos, cantidades y fechas antes de guardar datos.
- La contraseña se ingresa con `getpass`, por lo que no se muestra en pantalla.
- Los roles (admin y cliente) restringen el acceso a las funciones de administración.

## Contexto académico

- **Asignatura:** TI3021 Programación Orientada a Objeto Seguro
- **Carrera:** Analista Programador
- **Evaluación:** Evaluación Sumativa 4, "Desarrollo de Software para una Agencia de Viajes"
