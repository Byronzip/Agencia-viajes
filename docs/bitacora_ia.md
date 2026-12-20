# Bitácora de uso de IA – errores encontrados y corregidos

**Proyecto:** Viajes Aventura · TI3021 Programación Orientada a Objeto Seguro (ES4)
**Equipo:** Byron Ulloa · Camilo Sáez · Joaquín Mellado
**Herramienta de IA:** Claude (Anthropic), usada como asistente de auditoría y corrección de código.

Esta bitácora registra **solo los errores que se encontraron y se corrigieron** con ayuda de la IA. Para cada uno se indica qué se le pidió a la herramienta, el código antes y después, qué decidió el equipo y cómo se verificó.

**Criterio para aceptar una corrección:** el programa debe ejecutarse sin errores, el cambio debe respetar el diseño del equipo y el diagrama de clases, no puede introducir riesgos de seguridad y un integrante debe poder explicarlo. Ninguna corrección se integró sin ejecutar el sistema después.

---

## Resumen

| # | Fecha | Error | Archivo | Cómo se detectó | Decisión |
|---|---|---|---|---|---|
| 1 | 2026-11-20 | Faltaban los dos puntos en un `if` (`SyntaxError`) | `servicios.py` | Error al ejecutar | Aceptado |
| 2 | 2026-11-20 | Sangría desalineada en `PaqueteService.crear` (`IndentationError`) | `servicios.py` | Error al ejecutar | Aceptado |
| 3 | 2026-11-20 | Línea sobrante en `login()` | `servicios.py` | Auditoría con IA | Aceptado |
| 4 | 2026-11-20 | Todos los usuarios quedaban como administrador | `servicios.py` | Auditoría con IA | Aceptado |
| 5 | 2026-11-20 | El resultado de `validar_email()` se ignoraba | `servicios.py` | Auditoría con IA | Aceptado |
| 6 | 2026-11-20 | Tres errores en la consulta SQL de `_armar()` | `servicios.py` | Auditoría con IA | Aceptado |
| 7 | 2026-11-20 | Al crear un destino no se validaba el costo | `servicios.py` | Auditoría con IA | Aceptado |
| 8 | 2026-11-20 | A `Destino` le faltaba el atributo `pais` | `modelos.py` | Auditoría con IA | Aceptado |
| 9 | 2026-11-20 | Propiedades de `Paquete` fuera de la clase y con nombres distintos | `modelos.py` | Auditoría con IA | Aceptado |
| 10 | 2026-11-20 | Claves foráneas desactivadas en SQLite | `db.py` | Auditoría con IA | Aceptado |
| 11 | 2026-11-20 | Formato de fecha distinto entre el menú y el validador | `main.py` | Prueba en consola | Aceptado |
| 12 | 2026-11-20 | Un error en el menú de destinos expulsaba al menú principal | `main.py` | Prueba en consola | Aceptado |
| 13 | 2026-11-20 | `requirements.txt` guardado en UTF-16 | `requirements.txt` | Auditoría con IA | Aceptado |
| 14 | 2026-12-20 | Sobreventa de cupos al reservar al mismo tiempo | `servicios.py` | Revisión docente | Aceptado y probado |
| 15 | 2026-12-20 | El primer usuario registrado quedaba como administrador | `servicios.py`, `main.py` | Revisión docente | Aceptado y ajustado |
| 16 | 2026-12-20 | Sin bloqueo temporal tras intentos fallidos | `servicios.py`, `db.py` | Revisión docente | Aceptado |
| 17 | 2026-12-20 | Sin herencia ni encapsulamiento; el diagrama no coincidía con el código | `modelos.py`, `main.py`, diagramas | Revisión docente | Aceptado |

---

## Errores encontrados en la auditoría del código (2026-11-20)

**Qué se le pidió a la IA:** el programa no arrancaba y los errores aparecían de a uno. En lugar de corregir error por error, se le pidió a la IA revisar el proyecto completo y explicar cada problema encontrado.

### 1. Faltaban los dos puntos en un `if`

**Error:** `SyntaxError: expected ':'` al ejecutar `main.py`.

```python
# Antes
if not nombre.strip() or not pais.strip()
```
```python
# Después
if not nombre.strip() or not pais.strip():
```

**Decisión:** aceptado. **Verificación:** el archivo vuelve a compilar.

### 2. Sangría desalineada en `PaqueteService.crear`

**Error:** `IndentationError: unindent does not match any outer indentation level` en `return pid`. El método mezclaba 7, 11 y 16 espacios.

```python
# Antes (sangría inconsistente)
           for did in set(ids_destino):
               try:
                c.execute("INSERT INTO paquete_destinos ...", (pid, did))
               except sqlite3.IntegrityError:
                   raise ErrorValidacion(f"El destino {did} no es válido.")
              return pid
```
```python
# Después (4/8/12/16 espacios)
            for did in set(ids_destino):
                try:
                    c.execute("INSERT INTO paquete_destinos (paquete_id, destino_id) VALUES (?, ?)", (pid, did))
                except sqlite3.IntegrityError:
                    raise ErrorValidacion(f"El destino {did} no es válido.")
            return pid
```

**Decisión:** aceptado. Se reescribió el método con sangría uniforme y se usó *Convert Indentation to Spaces* en VS Code. **Verificación:** creación de un paquete con 2 destinos desde el menú.

### 3. Línea sobrante en `login()`

**Error:** una línea suelta intentaba llamar `.fetchone()` sobre una tupla, lo que provoca `AttributeError` en cada inicio de sesión.

```python
# Antes
f = c.execute("SELECT * FROM usuarios WHERE email = ?", (email.strip().lower(),)).fetchone()
(email.strip().lower(),).fetchone()
```
```python
# Después
f = c.execute("SELECT * FROM usuarios WHERE email = ?", (email.strip().lower(),)).fetchone()
```

**Decisión:** aceptado (se eliminó la línea). **Verificación:** inicio de sesión correcto e incorrecto.

### 4. Todos los usuarios quedaban como administrador

**Error de lógica y de seguridad:** se contaban los usuarios **con ese mismo email**. Como un email nuevo siempre da 0, cada persona que se registraba quedaba como administrador.

```python
# Antes
total = c.execute("SELECT COUNT(*) FROM usuarios WHERE email = ?", (email,)).fetchone()[0]
rol = "admin" if total == 0 else "cliente"
```
```python
# Después (corrección del 2026-11-20)
total = c.execute("SELECT COUNT(*) FROM usuarios").fetchone()[0]
rol = "admin" if total == 0 else "cliente"
```

**Decisión:** aceptado en ese momento. El 2026-12-20 se reemplazó por una solución más segura (ver error 15). **Verificación:** el segundo usuario registrado quedó como cliente.

### 5. El resultado de `validar_email()` se ignoraba

**Error:** `validar_email()` devuelve `True` o `False`, pero el código no revisaba el resultado, así que se aceptaban emails inválidos.

```python
# Antes
validar_email(email)
```
```python
# Después
if not validar_email(email):
    raise ErrorValidacion("Formato de email inválido.")
```

**Decisión:** aceptado. **Verificación:** registrar `byron@` muestra "Formato de email inválido".

### 6. Tres errores en la consulta SQL de `_armar()`

**Error:** (a) faltaba un espacio entre `d` y `JOIN`, por lo que Python unía los textos como `dJOIN`; (b) la condición usaba el alias `d` en vez de `pd`; (c) `COALESE` estaba mal escrito (es `COALESCE`).

```python
# Antes
"SELECT d.* FROM destinos d"
"JOIN paquete_destinos pd ON d.destino_id = d.id WHERE pd.paquete_id = ?",
...
"SELECT COALESE(SUM(personas), 0) FROM reservas WHERE paquete_id = ?"
```
```python
# Después
"SELECT d.* FROM destinos d "
"JOIN paquete_destinos pd ON pd.destino_id = d.id WHERE pd.paquete_id = ?",
...
"SELECT COALESCE(SUM(personas), 0) FROM reservas WHERE paquete_id = ?"
```

**Decisión:** aceptado. **Verificación:** listar paquetes muestra sus destinos y los cupos disponibles.

### 7. Al crear un destino no se validaba el costo

**Error:** el costo pasaba directo a la base de datos; un valor negativo provocaba un `IntegrityError` sin mensaje claro.

```python
# Antes
with conexion() as c:
    cur = c.execute("INSERT INTO destinos ...", (..., costo))
```
```python
# Después
costo = validar_costo(costo)
with conexion() as c:
    cur = c.execute("INSERT INTO destinos ...", (..., costo))
```

**Decisión:** aceptado. **Verificación:** un costo de `-5` muestra "El costo debe ser un número mayor a 0".

### 8. A `Destino` le faltaba el atributo `pais`

**Error:** la tabla `destinos` tiene la columna `pais`, pero la clase no. Al listar, `Destino(**dict(fila))` lanzaba `TypeError`.

```python
# Antes
class Destino:
    id: int
    nombre: str
    descripcion: str
    costo: float
```
```python
# Después
class Destino:
    id: int
    nombre: str
    pais: str
    descripcion: str
    costo: float
```

**Decisión:** aceptado. **Verificación:** la opción "Listar destinos" funciona.

### 9. Propiedades de `Paquete` fuera de la clase

**Error:** las `@property` estaban escritas sin sangría (fuera de la clase) y con nombres distintos a los que usaba `main.py` (`costo_por_Persona`, `disponiblews`).

```python
# Antes (al nivel del módulo, no dentro de Paquete)
@property
def costo_por_Persona(self) -> float:
    return sum(d.costo for d in self.destinos)

@property
def disponiblews(self) -> int:
    return self.cupos - self.ocupados
```
```python
# Después (dentro de la clase Paquete)
    @property
    def costo_por_persona(self) -> float:
        return sum(d.costo for d in self.destinos)

    @property
    def disponibles(self) -> int:
        return self.cupos - self.ocupados
```

**Decisión:** aceptado. **Verificación:** la opción "Ver paquetes" muestra el costo por persona y los cupos.

### 10. Claves foráneas desactivadas en SQLite

**Error:** SQLite no aplica las claves foráneas a menos que se activen en cada conexión, así que se podía borrar un destino que estaba dentro de un paquete.

```python
# Antes
conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
```
```python
# Después
conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
conn.execute("PRAGMA foreign_keys = ON")
```

**Decisión:** aceptado. **Verificación:** eliminar un destino en uso muestra "tiene paquetes asociados".

### 11. Formato de fecha distinto entre el menú y el validador

**Error:** el menú pedía `AAAA-MM-DD`, pero `validar_fecha()` espera `DD-MM-AAAA`, así que una fecha escrita como pedía el menú siempre era rechazada.

```python
# Antes (main.py)
input("Fecha inicio (AAAA-MM-DD): ")
```
```python
# Después
input("Fecha inicio (DD-MM-AAAA): ")
```

**Decisión:** aceptado (se mantuvo el formato chileno del validador). **Verificación:** paquete creado con `10-01-2027`.

### 12. Un error en el menú de destinos expulsaba al menú principal

**Error:** `menu_destinos()` no tenía `try/except`; cualquier `ErrorValidacion` subía hasta el menú principal y sacaba al administrador de la gestión de destinos.

```python
# Después (dentro del while de menu_destinos)
try:
    ...
except ErrorValidacion as e:
    print(f"⚠ {e}")
except ValueError:
    print("⚠ Ingresa un valor numérico válido.")
```

**Decisión:** aceptado. **Verificación:** un costo inválido muestra el aviso y el menú de destinos sigue abierto.

### 13. `requirements.txt` guardado en UTF-16

**Error:** el archivo se generó con `pip freeze > requirements.txt` en PowerShell, que guarda en UTF-16; en GitHub se veía con caracteres extraños.

**Corrección:** se reescribió en UTF-8 con una sola línea, `bcrypt==5.0.0`. **Decisión:** aceptado. **Verificación:** `pip install -r requirements.txt` funciona en un entorno nuevo.

---

## Mejoras pedidas en la revisión docente (2026-12-20)

**Qué se le pidió a la IA:** aplicar las observaciones del docente sobre concurrencia, creación del administrador, bloqueo de cuentas y POO, y probar cada cambio.

### 14. Sobreventa de cupos al reservar al mismo tiempo

**Error:** `reservar()` revisaba los cupos con una conexión y luego insertaba la reserva con **otra**. Si dos clientes reservaban a la vez, ambos veían cupos libres y ambos reservaban.

```python
# Antes
paquete = PaqueteService().obtener(id_paquete)        # conexión 1: revisa cupos
if personas > paquete.disponibles:
    raise ErrorValidacion(...)
total = paquete.costo_por_persona * personas
with conexion() as c:                                 # conexión 2: inserta
    cur = c.execute("INSERT INTO reservas ...", (...))
```
```python
# Después: todo dentro de una sola transacción
with conexion() as c:
    c.execute("BEGIN IMMEDIATE")   # bloquea la escritura desde el inicio
    f = c.execute("SELECT * FROM paquetes WHERE id = ?", (id_paquete,)).fetchone()
    if not f:
        raise ErrorValidacion("El paquete no existe.")
    paquete = PaqueteService()._armar(c, f)
    if not paquete.puede_reservar(personas):
        raise ErrorValidacion(f"Solo quedan {paquete.disponibles} cupos disponibles.")
    cur = c.execute("INSERT INTO reservas ...", (..., paquete.calcular_total(personas), ...))
```

**Decisión:** aceptado. También se agregó `timeout=10` a la conexión, para que una segunda reserva espere en lugar de fallar.
**Verificación:** prueba con 2 procesos que reservan 3 personas cada uno, al mismo tiempo, en un paquete de 5 cupos:

| Versión | Resultado | Personas reservadas |
|---|---|---|
| Anterior | Ambas reservas aceptadas | **6 de 5 (sobreventa)** |
| Nueva | Una aceptada, otra rechazada con "Solo quedan 2 cupos" | 3 de 5 (correcto) |

### 15. El primer usuario registrado quedaba como administrador

**Error de seguridad:** quien se registrara primero en una base vacía obtenía permisos de administrador desde el registro público.

```python
# Antes
total = c.execute("SELECT COUNT(*) FROM usuarios").fetchone()[0]
rol = "admin" if total == 0 else "cliente"
```
```python
# Después: el registro público siempre crea clientes
def registrar(self, nombre, email, password) -> int:
    return self._crear(nombre, email, password, "cliente")

def crear_administrador(self, nombre, email, password) -> int:
    """Solo se usa desde el script crear_admin.py."""
    return self._crear(nombre, email, password, "admin")
```

Se creó el script `crear_admin.py`, que pide los datos por consola o los lee de variables de entorno (`ADMIN_NOMBRE`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`), y la tabla tiene `CHECK (rol IN ('admin', 'cliente'))`. Si no hay administrador, `main.py` muestra un aviso con el comando a ejecutar.

**Decisión:** aceptado y ajustado: se eligió el script con variables de entorno opcionales para no escribir contraseñas en el código. **Verificación:** el primer registro público queda como `Cliente`; `crear_admin.py` crea un `Administrador`; una contraseña débil en el script es rechazada.

### 16. Sin bloqueo temporal tras intentos fallidos

**Error:** después de 3 intentos fallidos solo se cerraba el programa; al abrirlo de nuevo se podía seguir probando contraseñas sin límite.

```python
# Después: el bloqueo queda guardado en la base de datos
if f["bloqueado_hasta"] and datetime.fromisoformat(f["bloqueado_hasta"]) > ahora:
    raise ErrorValidacion(f"Cuenta bloqueada temporalmente. Intente de nuevo en {minutos} minuto(s).")
if verificar_password(password, f["password_hash"]):
    c.execute("UPDATE usuarios SET intentos_fallidos = 0, bloqueado_hasta = NULL WHERE id = ?", (f["id"],))
    return crear_usuario(f["id"], f["nombre"], f["email"], f["rol"])
intentos = f["intentos_fallidos"] + 1
if intentos >= MAX_INTENTOS:   # 3
    hasta = (ahora + timedelta(minutes=MINUTOS_BLOQUEO)).isoformat(timespec="seconds")   # 5 minutos
    c.execute("UPDATE usuarios SET intentos_fallidos = 0, bloqueado_hasta = ? WHERE id = ?", (hasta, f["id"]))
```

Se agregaron las columnas `intentos_fallidos` y `bloqueado_hasta` a `usuarios`, con una migración (`_migrar()`) que las añade a bases de datos existentes sin borrar datos.

**Decisión:** aceptado. **Verificación:** tras 3 contraseñas erróneas, incluso la contraseña correcta muestra "Cuenta bloqueada temporalmente… 5 minuto(s)"; pasado el plazo, el inicio de sesión funciona. La migración se probó sobre una copia de la base real: se conservaron los 2 usuarios, el destino, el paquete y la reserva.

### 17. Sin herencia ni encapsulamiento; el diagrama no coincidía con el código

**Error de diseño:** `Usuario` era una sola clase con un texto `rol`, y los permisos se revisaban comparando textos (`u.rol == "admin"`) en el menú.

```python
# Antes
@dataclass
class Usuario:
    id: int
    nombre: str
    email: str
    rol: str  # 'admin' o 'cliente'

# main.py
if u.rol == "admin":
```
```python
# Después: herencia, polimorfismo y encapsulamiento
@dataclass
class Usuario(ABC):                     # clase abstracta: no se instancia directamente
    id: int
    nombre: str
    email: str

    @property
    @abstractmethod
    def rol(self) -> str: ...           # solo lectura, la define cada subclase

    def es_admin(self) -> bool:
        return False

    def puede_gestionar(self) -> bool:
        return self.es_admin()

@dataclass
class Cliente(Usuario):
    @property
    def rol(self) -> str:
        return "cliente"

@dataclass
class Administrador(Usuario):
    @property
    def rol(self) -> str:
        return "admin"

    def es_admin(self) -> bool:         # polimorfismo: sobrescribe el método
        return True

# main.py
if u.puede_gestionar():
```

Además, `Paquete` encapsula sus reglas: `_ocupados` pasó a ser un atributo protegido y se agregaron `puede_reservar()` y `calcular_total()`, que usa `ReservaService`. Se actualizaron los diagramas de clases (Mermaid y draw.io), el modelo de datos, el BPMN de autenticación y la arquitectura.

**Decisión:** aceptado. **Verificación:** `Usuario(...)` lanza `TypeError` por ser abstracta; asignar `admin.rol = "cliente"` lanza `AttributeError`; el login devuelve un objeto `Cliente` o `Administrador` según el rol guardado; un cliente que escribe la opción 4 recibe "Opción inválida".
