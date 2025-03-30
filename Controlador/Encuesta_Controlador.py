from Modelo.Encuesta_Modelo import conectar_bd 
from pymongo import MongoClient
from flask import Blueprint, request, jsonify
from Vista.Encuesta_Vista import mostrar_datos_recibidos, error_formato_json

# Definir el blueprint
encuesta_bp = Blueprint('encuesta_bp', __name__)

# Conexión a MongoDB Atlas
#client = MongoClient('mongodb+srv://monstersle:<db_password>@cluster0.wtl3t.mongodb.net/')
#db = client['nombre_de_la_base_de_datos']  # Cambia por el nombre de la base de datos
#collection = db['nombre_de_la_coleccion']  # Cambia por el nombre de la colección


# Endpoint para recibir los datos de las encuestas de KoboToolbox
@encuesta_bp.route('/recibir-datos-kobo', methods=['POST'])
def recibir_datos():
    if request.is_json:
        datos_encuesta = request.get_json()  # Se reciben los datos de la encuesta en formato JSON
        return mostrar_datos_recibidos(datos_encuesta)
    else:
        return error_formato_json()

# Ruta de prueba para ver que el servidor esté corriendo
@encuesta_bp.route('/')
def index():
    return 'Servidor Flask funcionando correctamente por el equipo de SiembraPacifico los mas asperos del pedazo ', 200


#mongodb+srv://monstersle:<db_password>@cluster0.wtl3t.mongodb.net/