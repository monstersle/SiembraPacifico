from Modelo.Encuesta_Modelo import conectar_bd 
from pymongo import MongoClient
from flask import Blueprint, request, jsonify
from Vista.Encuesta_Vista import mostrar_datos_recibidos, error_formato_json

# Definir el blueprint
encuesta_bp = Blueprint('encuesta_bp', __name__)




# Endpoint para recibir los datos de las encuestas de KoboToolbox
@encuesta_bp.route('/recibir-datos-kobo', methods=['POST'])
def recibir_datos():
    if request.is_json:
        datos_encuesta = request.get_json()  # Se reciben los datos de la encuesta en formato JSON
        return mostrar_datos_recibidos(datos_encuesta)
    else:
        return error_formato_json()
    
            # Guardar los datos en MongoDB (llamando a la función del modelo)
        try:
            guardar_encuesta(datos_encuesta)
            return jsonify({'mensaje': 'Encuesta recibida y guardada correctamente en MongoDB'}), 200
        except Exception as e:
            return jsonify({'mensaje': f'Error al guardar la encuesta en la base de datos: {e}'}), 500
        else:
             return jsonify({'mensaje': 'El formato de los datos no es JSON'}), 400

# Ruta de prueba para ver que el servidor esté corriendo
@encuesta_bp.route('/')
def index():
    return 'Servidor Flask funcionando correctamente por el equipo de SiembraPacifico los mas asperos del pedazo ', 200


