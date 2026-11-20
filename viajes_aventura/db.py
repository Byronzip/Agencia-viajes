# Como podemos observar en este archivo se encuentra la conexión a la base de datos y la inicialización de las tablas, es decir, la creación de las tablas que se van a utilizar en el sistema. El administrador de contexto en este caso conexion() hace commit si todo sale bien, rollback si hay error y siempre cierra la conexión, para asi proporcionar mayor seguridad a la hora de cuelgues.


import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(__file__).parent / "viajes_aventura.db"

@contextmanager
def conexion(): 
    conn = sqlite3.connect(DB_PATH) 
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")  # sin esto SQLite no respeta las claves foráneas
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    
    finally:
        conn.close()

def inicializar_bd():
    with conexion() as c:
        c.executescript("""
    CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    rol TEXT NOT NULL DEFAULT 'cliente'
    );
    CREATE TABLE IF NOT EXISTS destinos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    pais TEXT NOT NULL,
    descripcion TEXT,
    costo REAL NOT NULL CHECK (costo > 0)
    );
    CREATE TABLE IF NOT EXISTS paquetes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    fecha_inicio TEXT NOT NULL,
    fecha_fin TEXT NOT NULL,
    cupos INTEGER NOT NULL CHECK (cupos > 0)
    );
    CREATE TABLE IF NOT EXISTS paquete_destinos (
    paquete_id INTEGER NOT NULL REFERENCES paquetes(id) ON DELETE CASCADE,
    destino_id INTEGER NOT NULL REFERENCES destinos(id),
    PRIMARY KEY (paquete_id, destino_id)
    );
    CREATE TABLE IF NOT EXISTS reservas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id),
    paquete_id INTEGER NOT NULL REFERENCES paquetes(id),
    personas INTEGER NOT NULL CHECK (personas > 0),
    total REAL NOT NULL,
    fecha_reserva TEXT NOT NULL
    );
    """)
