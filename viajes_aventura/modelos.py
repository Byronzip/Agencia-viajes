# Aqui en este archivo podemos observar las clases del sistema la función que cumple es que representa las entidades de negocio. Es la base del diagrama de clases UML y en si aplica POO.


from dataclasses import dataclass, field
from datetime import date

@dataclass
class Usuario:
    id: int # Identificador único del usuario
    nombre: str # Nombre del usuario
    email: str # Formato de correo electrónico
    rol: str  # 'admin' o 'cliente' 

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
    cupos: int # Número total de cupos disponibles
    destinos: list = field(default_factory=list)  # Lista de destinos incluidos en el paquete
    ocupados: int = 0 # Número de cupos ocupados

    @property
    def costo_por_persona(self) -> float:
        return sum(d.costo for d in self.destinos)  # costo calculado en base a los destinos

    @property
    def disponibles(self) -> int:
        return self.cupos - self.ocupados

@dataclass
class Reserva:
    id: int # Identificador único de la reserva
    usuario_id : int # Identificador del usuario que realiza la reserva
    paquete_id : int # Identificador del paquete reservado
    personas: int # Número de personas que realizan la reserva
    total: float # Costo total de la reserva, calculado como personas * costo_por_Persona del paquete
    fecha_reserva: str # Formato de fecha: 'DD-MM-YYYY'
    paquete_nombre: str = "" # Nombre del paquete reservado, se puede obtener del paquete_id

