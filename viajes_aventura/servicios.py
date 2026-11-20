import sqlite3
from datetime import date, datetime

from db import conexion
from modelos import Destino, Paquete, Reserva, Usuario
from seguridad import (ErrorValidacion, hashear_password, validar_costo,
                       validar_email, validar_entero_positivo, validar_fecha,
                       validar_password, verificar_password)

class AuthService:
    def registrar(self, nombre, email, password) -> int:
        nombre, email = nombre.strip(), email.strip().lower()
        # Validar los datos de entrada
        if not nombre or not email or not password:
            raise ErrorValidacion("Todos los campos son obligatorios.")
        if not validar_email(email):
            raise ErrorValidacion("Formato de email inválido.")
        validar_password(password)
        with conexion() as c:
            total = c.execute("SELECT COUNT(*) FROM usuarios").fetchone()[0]
            rol = "admin" if total == 0 else "cliente"   # el primer usuario registrado es el administrador
            try:
                cur = c.execute("INSERT INTO usuarios (nombre, email, password_hash, rol) VALUES (?, ?, ?, ?)",
                                (nombre.strip(), email, hashear_password(password), rol))
            except sqlite3.IntegrityError:
                raise ErrorValidacion("El email ya está registrado.")
            return cur.lastrowid

    def login(self, email, password) -> Usuario:
        with conexion() as c:
            f = c.execute("SELECT * FROM usuarios WHERE email = ?", (email.strip().lower(),)).fetchone()
        if f and verificar_password(password, f["password_hash"]):
            return Usuario(f["id"], f["nombre"], f["email"], f["rol"])
        return None

class DestinoService:
    def crear(self, nombre, pais, descripcion, costo) -> int:
        if not nombre.strip() or not pais.strip():
            raise ErrorValidacion("Todos los campos son obligatorios.")
        costo = validar_costo(costo)
        with conexion() as c:
            cur = c.execute("INSERT INTO destinos (nombre, pais, descripcion, costo) VALUES (?, ?, ?, ?)",
                            (nombre.strip(), pais.strip(), descripcion.strip(), costo))
            return cur.lastrowid

    def listar(self) -> list[Destino]:
        with conexion() as c:
            filas = c.execute("SELECT * FROM destinos").fetchall()
            return [Destino(**dict(f)) for f in filas]

    def modificar(self, id_destino, nombre, pais, descripcion, costo) -> None:
        if not nombre.strip() or not pais.strip():
            raise ErrorValidacion("Todos los campos son obligatorios.")
        costo = validar_costo(costo)
        with conexion() as c:
            cur = c.execute("UPDATE destinos SET nombre = ?, pais = ?, descripcion = ?, costo = ? WHERE id = ?",
                      (nombre.strip(), pais.strip(), descripcion.strip(), costo, id_destino))
            if cur.rowcount == 0:
                raise ErrorValidacion("Destino no encontrado.")
    
    def eliminar(self, id_destino) -> None:
        with conexion() as c:
            try:
                cur = c.execute("DELETE FROM destinos WHERE id = ?", (id_destino,))
            except sqlite3.IntegrityError:
                raise ErrorValidacion("No se puede eliminar el destino porque tiene paquetes asociados.")
            if cur.rowcount == 0:
                raise ErrorValidacion("Destino no encontrado.")

class PaqueteService:
    def crear(self, nombre, fecha_inicio, fecha_fin, cupos, ids_destino) -> int:
        if not nombre.strip():
            raise ErrorValidacion("El nombre del paquete es obligatorio.")
        fi, ff = validar_fecha(fecha_inicio), validar_fecha(fecha_fin)
        if ff < fi:
            raise ErrorValidacion("La fecha de fin no puede ser anterior a la fecha de inicio.")
        cupos = validar_entero_positivo(cupos)
        if not ids_destino:
            raise ErrorValidacion("Debe seleccionar al menos un destino para el paquete.")
        with conexion() as c:
            cur = c.execute("INSERT INTO paquetes (nombre, fecha_inicio, fecha_fin, cupos) VALUES (?, ?, ?, ?)",
                            (nombre.strip(), fi.isoformat(), ff.isoformat(), cupos))
            pid = cur.lastrowid
            for did in set(ids_destino):
                try:
                    c.execute("INSERT INTO paquete_destinos (paquete_id, destino_id) VALUES (?, ?)", (pid, did))
                except sqlite3.IntegrityError:
                    raise ErrorValidacion(f"El destino {did} no es válido.")
            return pid

    def _armar(self, c, f) -> Paquete:
        destinos = [Destino(**dict(d)) for d in c.execute(
            "SELECT d.* FROM destinos d "
            "JOIN paquete_destinos pd ON pd.destino_id = d.id WHERE pd.paquete_id = ?",
            (f["id"],))]
        ocupados = c.execute("SELECT COALESCE(SUM(personas), 0) FROM reservas WHERE paquete_id = ?",
                             (f["id"],)).fetchone()[0]
        return Paquete(f["id"], f["nombre"], date.fromisoformat(f["fecha_inicio"]),
                       date.fromisoformat(f["fecha_fin"]), f["cupos"], destinos, ocupados)

    def listar(self):
        with conexion() as c:
            return [self._armar(c, f) for f in
                    c.execute("SELECT * FROM paquetes ORDER BY id").fetchall()]

    def obtener(self, id_paquete):
        with conexion() as c:
            f = c.execute("SELECT * FROM paquetes WHERE id = ?", (id_paquete,)).fetchone()
            return self._armar(c, f) if f else None


class ReservaService:
    def reservar(self, usuario_id, id_paquete, personas) -> int:
        personas = validar_entero_positivo(personas)
        paquete = PaqueteService().obtener(id_paquete)
        if not paquete:
            raise ErrorValidacion("El paquete no existe.")
        if personas > paquete.disponibles:
            raise ErrorValidacion(f"Solo quedan {paquete.disponibles} cupos disponibles.")
        total = paquete.costo_por_persona * personas
        with conexion() as c:
            cur = c.execute(
                "INSERT INTO reservas (usuario_id, paquete_id, personas, total, fecha_reserva) "
                "VALUES (?,?,?,?,?)",
                (usuario_id, id_paquete, personas, total,
                 datetime.now().isoformat(timespec="seconds")))
            return cur.lastrowid

    def historial(self, usuario_id):
        with conexion() as c:
            filas = c.execute(
                "SELECT r.*, p.nombre AS paquete_nombre FROM reservas r "
                "JOIN paquetes p ON p.id = r.paquete_id "
                "WHERE r.usuario_id = ? ORDER BY r.id DESC", (usuario_id,)).fetchall()
        return [Reserva(**dict(f)) for f in filas]
