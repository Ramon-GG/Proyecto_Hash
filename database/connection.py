# Conexión a SQLite y creación de la tabla 'registros'.
import sqlite3
from config import DB_PATH


ESQUEMA = """
CREATE TABLE IF NOT EXISTS registros (
    id           INTEGER PRIMARY KEY,
    timestamp    TEXT NOT NULL,
    datos        TEXT NOT NULL,
    prev_hash    TEXT NOT NULL,
    hash_actual  TEXT NOT NULL UNIQUE
);
"""

# Abre y devuelve una conexión a la base de datos SQLite.
def conectar():
    return sqlite3.connect(DB_PATH)

# Crea la tabla 'registros' si todavía no existe.
def crear_base():
    with conectar() as con:
        con.execute(ESQUEMA)
    print(f"Base lista en: {DB_PATH}")
