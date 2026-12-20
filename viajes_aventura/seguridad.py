# La funcion de este archivo consiste en la centralización y la validación de datos de entrada y el hash de contraseñas con bcrypt (Nunca se guarda la contraseña en texto plano).

import re
from datetime import date, datetime
from importlib import import_module

try:
    bcrypt = import_module("bcrypt")
except ImportError:
    bcrypt = None


def _obtener_bcrypt():
    if bcrypt is None:
        raise RuntimeError(
            "Falta la dependencia 'bcrypt'. Instálela con: pip install bcrypt"
        )
    return bcrypt


class ErrorValidacion(Exception):
    """Error de datos ingresados por el usuario."""

# Bloqueo temporal de cuentas: tras MAX_INTENTOS fallidos, la cuenta queda bloqueada MINUTOS_BLOQUEO minutos.
MAX_INTENTOS = 3
MINUTOS_BLOQUEO = 5

EMAIL_RE = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")

def validar_email(email: str) -> bool:
    return bool(EMAIL_RE.match(email))

def validar_password(password: str) -> None:
    if len(password) < 8:
        raise ErrorValidacion("La contraseña debe tener al menos 8 caracteres.")
    if not re.search(r"[A-Z]", password) or not re.search(r"\d", password):
        raise ErrorValidacion("La contraseña debe incluir una mayúscula y un número.")

def hashear_password(password: str) -> str:
    return _obtener_bcrypt().hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def verificar_password(password: str, hash_guardado: str) -> bool:
    return _obtener_bcrypt().checkpw(password.encode("utf-8"), hash_guardado.encode("utf-8"))

def validar_costo(valor) -> float:
    try:
        costo = float(valor)
    except (TypeError, ValueError):
        raise ErrorValidacion("El costo debe ser un número.")
    if costo <= 0:
        raise ErrorValidacion("El costo debe ser un número mayor a 0.")
    return costo

def validar_entero_positivo(valor) -> int:
    try:
        numero = int(valor)
    except (TypeError, ValueError):
        raise ErrorValidacion("Debe ingresar un número entero.")
    if numero <= 0:
        raise ErrorValidacion("El número debe ser mayor a 0.")   
    return numero

def validar_fecha(texto: str) -> date:
    try:
        return datetime.strptime(texto.strip(), "%d-%m-%Y").date()
    except (TypeError, ValueError):
        raise ErrorValidacion("Debe ingresar una fecha válida en formato dd-mm-yyyy.")
