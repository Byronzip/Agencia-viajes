# Viajes Aventura

## Instalación

### 1. Clonar el repositorio

```
git clone https://github.com/Byronzip/Agencia-viajes.git
cd Agencia-viajes/viajes_aventura
```

### 2. Crear y activar el entorno virtual

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si PowerShell muestra un error de permisos al activar, ejecuta una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y vuelve a intentar.

### 3. Instalar las dependencias

```
pip install -r requirements.txt
```

### 4. Crear el administrador (una sola vez)

```
python crear_admin.py
```

### 5. Ejecutar el sistema

```
python main.py
```

Ejecútalo desde la terminal (no desde la consola de depuración) y dentro de la carpeta `viajes_aventura`. La base de datos se crea automáticamente la primera vez.
