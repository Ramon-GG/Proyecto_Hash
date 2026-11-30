# Repositorio: consultas SQL para guardar y leer registros.
import sqlite3

from entities.registro import Registro

# Encapsula el acceso a la tabla 'registros' en la base de datos.
class RegistroRepository:
    # Guarda la conexión que usarán las consultas.
    def __init__(self, con: sqlite3.Connection):
        self.con = con

    # Inserta un registro nuevo en la tabla.
    def insertar(self, registro: Registro) -> None:
        self.con.execute(
            "INSERT INTO registros (id, timestamp, datos, prev_hash, hash_actual) "
            "VALUES (?, ?, ?, ?, ?)",
            (registro.id, registro.timestamp, registro.datos,
             registro.prev_hash, registro.hash_actual),
        )

    # Devuelve el último registro de la cadena (o None si está vacía).
    def obtener_ultimo(self) -> Registro | None:
        fila = self.con.execute(
            "SELECT id, timestamp, datos, prev_hash, hash_actual "
            "FROM registros ORDER BY id DESC LIMIT 1"
        ).fetchone()
        return Registro(*fila) if fila else None

    # Devuelve todos los registros ordenados por id.
    def listar_todos(self) -> list[Registro]:
        filas = self.con.execute(
            "SELECT id, timestamp, datos, prev_hash, hash_actual "
            "FROM registros ORDER BY id ASC"
        ).fetchall()
        return [Registro(*fila) for fila in filas]
    
