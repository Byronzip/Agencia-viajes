# 1. Requerimientos del sistema – Viajes Aventura (criterio 4.1.1)

**Proyecto:** Desarrollo de Software para una Agencia de Viajes · TI3021 Programación Orientada a Objeto Seguro
**Equipo:** Byron Ulloa · Camilo Sáez · Joaquín Mellado

Prioridad con método **MoSCoW**: **Alta (Must)** = indispensable para resolver el problema del cliente · **Media (Should)** = importante, pero el sistema funciona sin él · **Baja (Could)** = mejora deseable.

---

## 1.1 De la problemática a los requerimientos

| Problema planteado por el cliente | Requerimientos que lo resuelven |
|---|---|
| Falta de control de los destinos disponibles | RF01 – RF04 |
| Dificultades en la gestión de paquetes turísticos | RF05 – RF08 |
| Problemas en el registro y seguimiento de reservas | RF12 – RF15 |
| Riesgos en la gestión de datos sensibles de clientes | RF09 – RF11, RNF01 – RNF10 |
| Procesos manuales que afectan la eficiencia | Todo el sistema, en especial RNF11 (persistencia) |

---

## 1.2 Requerimientos funcionales (RF)

Formato: *"El sistema debe…"*. La última columna indica dónde está implementado en el código.

### Gestión de destinos

| ID | Requerimiento | Actor | Prioridad | Estado | Implementación |
|---|---|---|---|---|---|
| RF01 | El sistema debe permitir registrar un destino turístico con nombre, país, descripción y costo. | Administrador | Alta | ✅ Implementado | `DestinoService.crear()` |
| RF02 | El sistema debe permitir modificar la información de un destino existente. | Administrador | Alta | ✅ Implementado | `DestinoService.modificar()` |
| RF03 | El sistema debe permitir eliminar un destino, siempre que no forme parte de un paquete. | Administrador | Alta | ✅ Implementado | `DestinoService.eliminar()` |
| RF04 | El sistema debe listar los destinos registrados. | Administrador | Alta | ✅ Implementado | `DestinoService.listar()`, `mostrar_destinos()` |

### Gestión de paquetes turísticos

| ID | Requerimiento | Actor | Prioridad | Estado | Implementación |
|---|---|---|---|---|---|
| RF05 | El sistema debe permitir crear un paquete turístico combinando uno o más destinos. | Administrador | Alta | ✅ Implementado | `PaqueteService.crear()` |
| RF06 | El sistema debe permitir definir el nombre, la fecha de inicio, la fecha de término y los cupos del paquete. | Administrador | Alta | ✅ Implementado | `PaqueteService.crear()` |
| RF07 | El sistema debe calcular el costo por persona del paquete como la suma de los costos de sus destinos. | Sistema | Alta | ✅ Implementado | `Paquete.costo_por_persona` |
| RF08 | El sistema debe mostrar la disponibilidad de cada paquete (cupos disponibles sobre cupos totales). | Cliente / Administrador | Alta | ✅ Implementado | `Paquete.disponibles`, `mostrar_paquetes()` |

### Usuarios y reservas

| ID | Requerimiento | Actor | Prioridad | Estado | Implementación |
|---|---|---|---|---|---|
| RF09 | El sistema debe permitir que un usuario se registre con nombre, email y contraseña. | Cliente | Alta | ✅ Implementado | `AuthService.registrar()` |
| RF10 | El sistema debe permitir que un usuario se autentique con email y contraseña. | Cliente / Administrador | Alta | ✅ Implementado | `AuthService.login()` |
| RF11 | El registro público debe crear siempre clientes; los administradores solo se crean de forma controlada con el script `crear_admin.py` (por consola o variables de entorno). | Sistema | Alta | ✅ Implementado | `AuthService.registrar()`, `AuthService.crear_administrador()`, `crear_admin.py` |
| RF12 | El sistema debe permitir reservar un paquete indicando la cantidad de personas. | Cliente | Alta | ✅ Implementado | `ReservaService.reservar()` |
| RF13 | El sistema debe calcular el total de la reserva (costo por persona × cantidad de personas). | Sistema | Alta | ✅ Implementado | `ReservaService.reservar()` |
| RF14 | El sistema debe almacenar las reservas en una base de datos. | Sistema | Alta | ✅ Implementado | tabla `reservas` |
| RF15 | El sistema debe permitir al usuario consultar su historial de reservas. | Cliente | Alta | ✅ Implementado | `ReservaService.historial()` |
| RF16 | El sistema debe mostrar un menú distinto según el rol del usuario autenticado. | Sistema | Alta | ✅ Implementado | `menu_usuario()` |

### Requerimientos identificados para versiones futuras

| ID | Requerimiento | Actor | Prioridad | Estado |
|---|---|---|---|---|
| RF17 | El sistema debería permitir al cliente cancelar sus propias reservas. | Cliente | Media | ⏳ Pendiente |
| RF18 | El sistema debería permitir modificar y eliminar paquetes sin reservas. | Administrador | Media | ⏳ Pendiente |
| RF19 | El sistema podría permitir al administrador ver todas las reservas registradas. | Administrador | Baja | ⏳ Pendiente |
| RF20 | El sistema podría impedir crear paquetes con fecha de inicio anterior a la fecha actual. | Sistema | Baja | ⏳ Pendiente |

---

## 1.3 Requerimientos no funcionales (RNF)

| ID | Categoría | Requerimiento | Prioridad | Implementación |
|---|---|---|---|---|
| RNF01 | Seguridad | Las contraseñas deben almacenarse como hash con *salt* usando **bcrypt**, nunca en texto plano. | Alta | `seguridad.hashear_password()` |
| RNF02 | Seguridad | Las contraseñas deben tener al menos 8 caracteres, una mayúscula y un número. | Alta | `seguridad.validar_password()` |
| RNF03 | Seguridad | La contraseña no debe mostrarse en pantalla mientras se escribe. | Media | `getpass.getpass()` en `main.py` |
| RNF04 | Seguridad | Tras 3 intentos fallidos, la cuenta debe quedar bloqueada temporalmente 5 minutos (registrado en la BD) y el programa se cierra. | Alta | `AuthService.login()`, `main()` |
| RNF05 | Seguridad | Ante un login fallido, el mensaje debe ser genérico ("Credenciales inválidas") para no revelar si el email existe. | Media | `AuthService.login()`, `main()` |
| RNF06 | Seguridad | Todas las consultas SQL deben ser parametrizadas (`?`) para prevenir inyección SQL. | Alta | `servicios.py` |
| RNF07 | Seguridad | Solo el administrador debe acceder a la gestión de destinos y a la creación de paquetes. | Alta | `menu_usuario()` |
| RNF08 | Seguridad | Las dependencias deben provenir del repositorio oficial PyPI y quedar fijadas en `requirements.txt`. | Alta | `bcrypt==5.0.0` |
| RNF09 | Integridad | Todos los datos ingresados deben validarse antes de guardarse (email, costo > 0, enteros positivos, fechas DD-MM-AAAA, fecha de término ≥ inicio, cupos suficientes). | Alta | `seguridad.py`, `servicios.py` |
| RNF10 | Integridad | La base de datos debe impedir datos inconsistentes: email único, valores mayores a 0 y claves foráneas activas (no se borra un destino en uso). | Alta | `db.py` (`UNIQUE`, `CHECK`, `PRAGMA foreign_keys`) |
| RNF11 | Persistencia | La información debe conservarse entre ejecuciones en una base de datos SQLite. | Alta | `db.py`, `viajes_aventura.db` |
| RNF12 | Confiabilidad | Cada operación debe confirmarse por completo o deshacerse si ocurre un error (commit / rollback). | Alta | `db.conexion()` |
| RNF16 | Concurrencia | La revisión de cupos y el registro de una reserva deben ocurrir en la misma transacción para evitar sobreventa cuando dos clientes reservan a la vez. | Alta | `ReservaService.reservar()` (`BEGIN IMMEDIATE`) |
| RNF13 | Mantenibilidad | El código debe aplicar POO y separarse en capas: presentación, lógica, seguridad, modelos y persistencia. | Alta | estructura de archivos |
| RNF14 | Usabilidad | El sistema debe mostrar mensajes de error claros y no cerrarse ante un dato inválido o un Ctrl+C. | Media | `try/except` en `main.py` |
| RNF15 | Portabilidad | El sistema debe ejecutarse con Python 3.10 o superior en Windows, Linux o macOS, con un entorno virtual por integrante. | Media | `requirements.txt`, `.gitignore` |
