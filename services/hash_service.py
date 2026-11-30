# Servicio de hash: calcula el SHA-256 de cada registro.
import hashlib


# Calcula el hash SHA-256 uniendo id, fecha, datos y hash anterior.
def calcular_hash(id_registro: int, timestamp: str, datos: str, prev_hash: str) -> str:
    contenido = f"{id_registro}|{timestamp}|{datos}|{prev_hash}"
    return hashlib.sha256(contenido.encode("utf-8")).hexdigest()
