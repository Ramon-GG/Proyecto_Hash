# Entidad Registro: representa un bloque de la cadena.
from dataclasses import dataclass


# Bloque inmutable de la cadena: id, fecha, datos, hash anterior y hash propio.
@dataclass(frozen=True)
class Registro:
    id: int
    timestamp: str
    datos: str
    prev_hash: str
    hash_actual: str

    
