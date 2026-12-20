# Aqui en este archivo podemos observar las clases del sistema la función que cumple es que representa las entidades de negocio. Es la base del diagrama de clases UML y en si aplica POO.
# POO aplicada: herencia (Usuario -> Cliente / Administrador), polimorfismo (cada rol define sus permisos)
# y encapsulamiento (el rol es de solo lectura y las reglas de cupos viven dentro de Paquete).

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Usuario(ABC):
    """Clase base abstracta: no se puede crear un Usuario 'genérico', solo Cliente o Administrador."""
    id: int # Identificador único del usuario
    nombre: str # Nombre del usuario
    email: str # Formato de correo electrónico

    @property
    @abstractmethod
    def rol(self) -> str:
        """Rol de solo lectura: lo define cada subclase y no se puede cambiar desde fuera."""

    def es_admin(self) -> bool:
        return False

    def puede_gestionar(self) -> bool:
        """¿Puede gestionar destinos y crear paquetes?"""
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

    def es_admin(self) -> bool:  # polimorfismo: sobrescribe el método de Usuario
        return True


def crear_usuario(id: int, nombre: str, email: str, rol: str) -> Usuario:
    """Fábrica: convierte una fila de la BD en el objeto de la subclase correcta."""
    clase = Administrador if rol == "admin" else Cliente
    return clase(id, nombre, email)


@dataclass
class Destino:
    id: int # Identificador único del destino
    nombre: str # Nombre del destino
    pais: str # País del destino
    descripcion: str # Descripción del destino
    costo: float # Costo del destino


@dataclass
class Paquete:
    id: int # Identificador único del paquete
    nombre: str # Nombre del paquete de viaje
    fecha_inicio: date # Fecha de inicio del paquete
    fecha_fin: date # Fecha de término del paquete
    cupos: int # Número total de cupos del paquete
    destinos: list = field(default_factory=list)  # Lista de destinos incluidos en el paquete
    _ocupados: int = 0 # Cupos ya reservados (protegido: solo lo calcula el sistema)

    @property
    def ocupados(self) -> int:
        return self._ocupados

    @property
    def costo_por_persona(self) -> float:
        return sum(d.costo for d in self.destinos)  # costo calculado en base a los destinos

    @property
    def disponibles(self) -> int:
        return self.cupos - self._ocupados

    def puede_reservar(self, personas: int) -> bool:
        """Regla de negocio encapsulada: ¿alcanzan los cupos para estas personas?"""
        return 0 < personas <= self.disponibles

    def calcular_total(self, personas: int) -> float:
        return self.costo_por_persona * personas


@dataclass
class Reserva:
    id: int # Identificador único de la reserva
    usuario_id : int # Identificador del usuario que realiza la reserva
    paquete_id : int # Identificador del paquete reservado
    personas: int # Número de personas que realizan la reserva
    total: float # Costo total de la reserva, calculado como personas * costo_por_persona del paquete
    fecha_reserva: str # Fecha y hora en que se hizo la reserva
    paquete_nombre: str = "" # Nombre del paquete reservado, se puede obtener del paquete_id
