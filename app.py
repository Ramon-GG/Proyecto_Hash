# Punto de entrada web: crea la app Flask, registra rutas y prepara la base de datos.
import json

from flask import Flask, app, request

from config import SECRET_KEY
from database.connection import conectar, crear_base
from services.cadena_service import CadenaService
from utils.fechas import a_local
from controller.controller import bp


# Crea y configura la aplicación Flask (plantillas, filtros, rutas y base de datos).
def crear_app() -> Flask:
    app = Flask(__name__, template_folder="web/templates", static_folder="web/static")
    app.secret_key = SECRET_KEY

    # Filtros para usar dentro de las plantillas
    app.jinja_env.filters["hora_local"] = a_local
    app.jinja_env.filters["codigo"] = _codigo
 

    app.register_blueprint(bp)

    #Se encarga de verificar la base de datos antes de cada request, para asegurarse de que la tabla y el bloque génesis existan
    @app.before_request
    def verificar_base_datos():
        preparar_base()
    
    # Al arrancar: asegurar que la tabla exista y que haya bloque génesis
    crear_base()
    con = conectar()
    try:
        CadenaService(con).inicializar()
    finally:
        con.close()
    return app

# Crea la tabla si no existe y el bloque génesis si la cadena está vacía.
def preparar_base() -> None:
    """Garantiza que existan la tabla y el bloque génesis."""
    crear_base()
    con = conectar()
    try:
        CadenaService(con).inicializar()

    finally:
        con.close()

# Filtro de plantilla: saca el código del JSON guardado en 'datos'.
def _codigo(datos: str) -> str:
    """Extrae el código del JSON de 'datos'; si fue alterado, muestra el texto tal cual."""
    try:
        return json.loads(datos).get("codigo", datos)
    except (ValueError, AttributeError):
        return datos








if __name__ == "__main__":
    crear_app().run(debug=True)
