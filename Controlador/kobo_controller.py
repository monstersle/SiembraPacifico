# Controlador/kobo_controller.py

from Servicios.encuesta_service import EncuestaService
from pymongo import MongoClient
from flask import Blueprint, request, jsonify

# Definir el blueprint
encuesta_bp = Blueprint('encuesta_bp', __name__)
encuesta_service = EncuestaService()

# Endpoint para recibir los datos de las encuestas de KoboToolbox
@encuesta_bp.route('/recibir-datos-kobo', methods=['POST'])
def recibir_datos():
    if not request.is_json:
        return jsonify({"error": "Formato inválido. Se esperaba JSON"}), 400

    datos = request.get_json()
    
    # Mapeo de encuestado
    datos_filtrados_encuestado = {
            "departamento_encuesta": datos.get("departamento_encuesta"),
            "municipio_encuesta": datos.get("municipio_encuesta"),
            "vereda": datos.get("vereda"),
            "tipo_territorio_encuesta": datos.get("tipo_territorio_encuesta"),
            "nombre_territorio_encuesta": datos.get("nombre_territorio_encuesta"),
            "ubicacion_predio": datos.get("ubicacion_predio"),
            "nombre_predio": datos.get("nombre_predio"),
            "nombres_encuestado": datos.get("nombres_encuestado"),
            "apellidos_encuestado": datos.get("apellidos_encuestado"),
            "tipo_documento": datos.get("tipo_documento"),
            "otro_tipo_documento": datos.get("otro_tipo_documento"),
            "numero_documento": datos.get("numero_documento"),
            "foto_delantera": datos.get("foto_delantera"),
            "foto_trasera": datos.get("foto_trasera"),
            "estado_civil": datos.get("estado_civil"),
            "telefono_encuestado": datos.get("telefono_encuestado"),
            "correo_encuestado": datos.get("correo_encuestado")
        }
        
    # Mapeo del predio
    datos_filtrados_predio = {
        "departamento_predio": datos.get("departamento_predio"),
        "municipio_predio": datos.get("municipio_predio"),
        "ubicacion_predio": {
            "latitud": datos.get("latitud_predio"),
            "longitud": datos.get("longitud_predio"),
            "altitud": datos.get("altitud_predio"),
            "precision": datos.get("precision_predio")
            },
        "nombre_predio": datos.get("nombre_predio")
        }
    
    # Mapeo del núcleo familiar
    datos_filtrados_nucleo_familiar = datos.get("nucleo_familiar", [])
    
    nucleo_familiar = []
    for integrante in datos_filtrados_nucleo_familiar:
        nucleo_familiar.append({
            "num_integrantes": integrante.get("num_integrantes"),
            "nuevo_integrante": integrante.get("nuevo_integrante"),
            "tipo_integrante": integrante.get("tipo_integrante"),
            "otro_tipo_integrante": integrante.get("otro_tipo_integrante"),
            "sexo_integrante": integrante.get("sexo_integrante"),
            "edad_integrante": integrante.get("edad_integrante"),
            "leer_escribir": integrante.get("leer_escribir"),
            "nivel_escolaridad": integrante.get("nivel_escolaridad"),
            "estudia_actualmente": integrante.get("estudia_actualmente"),
            "recibe_ingreso": integrante.get("recibe_ingreso"),
            "cual_ingreso": integrante.get("cual_ingreso"),
            "embarazo_lactando": integrante.get("embarazo_lactando"),
            "tiene_discapacidad": integrante.get("tiene_discapacidad"),
            "tipo_discapapacidad": integrante.get("tipo_discapapacidad"),
            "grupo_etnico": integrante.get("grupo_etnico"),
            "otro_grupo_etnico": integrante.get("otro_grupo_etnico"),
            "ocupacion_actual": integrante.get("ocupacion_actual"),
            "empleado_en": integrante.get("empleado_en"),
            "independiente_en": integrante.get("independiente_en"),
            "otra_ocupacion": integrante.get("otra_ocupacion")
        })
        


    try:
        datos_encuesta = {
        "encuestador": {
            "cedula": datos.get("cedula_encuestador")
        },
        "encuestado": datos_filtrados_encuestado,
        "predio": datos_filtrados_predio,
        "nucleo_familiar": nucleo_familiar,
        "_attachments": datos.get("_attachments", [])
        }

        resultado = encuesta_service.insertar_encuesta_completa(datos_encuesta)
        return jsonify(resultado), 201 if "encuesta_id" in resultado else 400
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 403  # Por ejemplo, si el encuestador no existe
    except Exception as e:
        return jsonify({"error": "Error interno del servidor", "detalles": str(e)}), 500

# Ruta de prueba para ver que el servidor esté corriendo
@encuesta_bp.route('/')
def index():
    return 'Servidor Flask funcionando correctamente por el equipo de SiembraPacifico los mas asperos del pedazo ', 200


