# Entidad Resultado: guarda el resultado de verificar la cadena.
from dataclasses import dataclass

# Resultado de la verificación: si es válida, cuántos revisó y dónde/por qué se rompió.
@dataclass(frozen=True)
class Resultado:
    valida: bool
    registros_revisados: int
    id_roto: int | None = None
    motivo: str | None = None
