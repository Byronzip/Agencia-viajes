# 2. Modelado de la solución – UML y BPMN (criterio 4.1.2)

Todos los diagramas se construyeron a partir del código real del proyecto. Las imágenes están en `docs/img/` (listas para pegar en el informe) y los archivos editables en `docs/src/` (Mermaid `.mmd` y Graphviz `.dot`; se pueden abrir y modificar en https://mermaid.live).

---

## 2.1 Arquitectura en capas

![Arquitectura](img/00_arquitectura.png)

El sistema se organiza en capas con responsabilidades separadas:

- **`main.py` (presentación):** menús por consola. No accede a la base de datos.
- **`servicios.py` (lógica de negocio):** reglas del sistema y consultas SQL.
- **`seguridad.py`:** hash de contraseñas y validación de datos.
- **`modelos.py`:** clases del dominio (POO).
- **`db.py` (persistencia):** conexión a SQLite, creación de tablas y control de transacciones.

---

## 2.2 Diagrama de casos de uso

![Casos de uso](img/01_casos_de_uso.png)

- **Actores:** *Cliente* y *Administrador*. El administrador **hereda** todas las funciones del cliente (generalización) y además gestiona destinos y crea paquetes.
- **«include»:** *Calcular costo* se ejecuta siempre al ver paquetes, al reservar y al crear un paquete. *Validar datos* se ejecuta siempre al registrarse, al reservar, al gestionar destinos y al crear paquetes.

---

## 2.3 Diagrama de clases – modelo de dominio

![Clases del dominio](img/02a_clases_dominio.png)

| Relación | Tipo | Multiplicidad | Significado |
|---|---|---|---|
| Cliente → Usuario | Herencia (generalización) | – | Cliente es un Usuario; define su rol como `cliente`. |
| Administrador → Usuario | Herencia (generalización) | – | Administrador es un Usuario; sobrescribe `es_admin()` y puede gestionar destinos y paquetes. |
| Usuario → Reserva | Asociación | 1 a 0..* | Un usuario puede tener muchas reservas; cada reserva es de un usuario. |
| Reserva → Paquete | Asociación | 0..* a 1 | Muchas reservas pueden corresponder al mismo paquete. |
| Paquete ◇— Destino | Agregación | 0..* a 1..* | Un paquete incluye uno o más destinos, y un destino puede estar en varios paquetes. El destino existe aunque el paquete se elimine. |

`Usuario` es una **clase abstracta**: no se puede crear directamente, solo `Cliente` o `Administrador` (la función `crear_usuario()` elige la subclase según el rol guardado). El rol es una propiedad de **solo lectura** definida por cada subclase (polimorfismo), y los permisos se consultan con `puede_gestionar()` en vez de comparar textos.

`Paquete` encapsula sus reglas: `_ocupados` es un atributo protegido, y los métodos `costo_por_persona`, `disponibles`, `puede_reservar()` y `calcular_total()` concentran el cálculo de cupos y costos.

## 2.4 Diagrama de clases – servicios y dependencias

![Clases de servicios](img/02b_clases_servicios.png)

Cada servicio **depende** (línea punteada) del módulo `seguridad` para validar, y crea o devuelve objetos del dominio. `ReservaService` usa `PaqueteService._armar()` **dentro de la misma transacción** (`BEGIN IMMEDIATE`) para revisar los cupos e insertar la reserva sin riesgo de sobreventa. `AuthService` crea clientes desde el registro público y administradores solo desde el script `crear_admin.py`. Las validaciones lanzan la excepción propia `ErrorValidacion`, que `main.py` captura para mostrar el mensaje al usuario. Todos los servicios usan `db.conexion()` (ver arquitectura).

---

## 2.5 Modelo de datos (entidad–relación)

![Modelo de datos](img/03_modelo_datos.png)

- **5 tablas:** `usuarios`, `destinos`, `paquetes`, `paquete_destinos` y `reservas`.
- `paquete_destinos` es la **tabla intermedia** que resuelve la relación muchos a muchos entre paquetes y destinos.
- **Restricciones:** `email` único, `CHECK > 0` en costo, cupos y personas, y claves foráneas activadas con `PRAGMA foreign_keys = ON`.

---

## 2.6 BPMN – Registro e inicio de sesión

![BPMN autenticación](img/04_bpmn_autenticacion.png)

## 2.7 BPMN – Gestión de destinos y creación de paquetes

![BPMN paquetes](img/06_bpmn_paquetes.png)

## 2.8 BPMN – Proceso de reserva

![BPMN reserva](img/05_bpmn_reserva.png)

**Notación usada en los BPMN:** cada recuadro amarillo es un **carril** (*lane*) dentro de la piscina *Viajes Aventura* · ● evento de inicio · ◉ evento de fin · rectángulo = tarea · rombo = compuerta exclusiva (decisión) · cilindro = almacén de datos (BD).

> Si el docente exige la notación BPMN 2.0 estricta (íconos oficiales de eventos y compuertas), estos tres flujos se pueden redibujar tal cual en **bpmn.io** (gratis, online) o **Bizagi Modeler**: las tareas, decisiones y carriles son los mismos.

---

## 2.9 Trazabilidad: requerimientos ↔ modelos ↔ código

| Requerimiento | Caso de uso | Clase / método | BPMN |
|---|---|---|---|
| RF01 – RF04 | Gestionar destinos | `Destino`, `DestinoService` | 2.7 |
| RF05 – RF06 | Crear paquete turístico | `Paquete`, `PaqueteService.crear()` | 2.7 |
| RF07 | Calcular costo del paquete | `Paquete.costo_por_persona` | 2.7, 2.8 |
| RF08 | Ver paquetes y disponibilidad | `Paquete.disponibles`, `PaqueteService.listar()` | 2.8 |
| RF09, RF11 | Registrarse | `AuthService.registrar()`, `crear_administrador()`, `Cliente`, `Administrador` | 2.6 |
| RF10, RF16 | Iniciar sesión | `AuthService.login()`, `menu_usuario()` | 2.6 |
| RF12 – RF14 | Reservar paquete | `Reserva`, `ReservaService.reservar()` | 2.8 |
| RF15 | Consultar historial de reservas | `ReservaService.historial()` | – |
| RNF01 – RNF05 | Registrarse / Iniciar sesión | `seguridad.hashear_password()`, `verificar_password()` | 2.6 |
| RNF09 | Validar datos ingresados | módulo `seguridad`, `ErrorValidacion` | 2.6 – 2.8 |
| RNF10 – RNF12 | – | `db.conexion()`, `db.inicializar_bd()` | almacenes de datos |
