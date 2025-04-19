# Controlador/kobo_controller.py

from Servicios.encuesta_service import EncuestaService
from pymongo import MongoClient
from flask import Blueprint, request, jsonify
import json

# Definir el blueprint
encuesta_bp = Blueprint('encuesta_bp', __name__)
encuesta_service = EncuestaService()

# Endpoint para recibir los datos de las encuestas de KoboToolbox
@encuesta_bp.route('/recibir-datos-kobo', methods=['POST'])
def recibir_datos():
    try:
        # Verificar si los datos vienen en formato JSON
        if not request.is_json:
            return jsonify({"error": "Los datos no están en formato JSON"}), 400
        
        datos_completos = request.get_json()
        print("Datos recibidos:", datos_completos)  # Para depuración
        
        # Extraer la cédula del encuestador
        cedula_encuestador = datos_completos.get("group_sp9ki08/cedula_encuestador")
        
        # Si estás en fase de pruebas, podrías registrar automáticamente al encuestador
        # en lugar de rechazar la solicitud
        encuestador_existente = encuestador_service.buscar_por_cedula(cedula_encuestador)
        if not encuestador_existente:
            # Opción 1: Rechazar la solicitud
            return jsonify({"error": f"El encuestador con cédula {cedula_encuestador} no está registrado."}), 400
            
            # Opción 2: Registrar automáticamente al encuestador para pruebas
            # nuevo_encuestador = {
            #     "nombre": datos_completos.get("group_sp9ki08/nombre_encuestador", ""),
            #     "cedula": cedula_encuestador,
            #     "codigo": datos_completos.get("group_sp9ki08/codigo_encuestador", "")
            # }
            # encuestador_service.insertar(nuevo_encuestador)
        
        # Extraer ubicación correctamente
        ubicacion_raw = datos_completos.get("group_sp9ki08/ubicacion_predio", "").split()
        
        # Preparar datos del encuestado
        datos_encuestado = {
            "nombres_encuestado": datos_completos.get("group_zm3rr83/nombres_encuestado"),
            "apellidos_encuestado": datos_completos.get("group_zm3rr83/apellidos_encuestado"),
            "tipo_documento": datos_completos.get("group_zm3rr83/tipo_documento"),
            "numero_documento": datos_completos.get("group_zm3rr83/numero_documento"),
            "estado_civil": datos_completos.get("group_zm3rr83/estado_civil"),
            "telefono_encuestado": datos_completos.get("group_zm3rr83/telefono_encuestado"),
            "correo_encuestado": datos_completos.get("group_zm3rr83/correo_encuestado"),
            "num_integrantes": datos_completos.get("group_zm3rr83/num_integrantes")
        }
        
        # Preparar datos del predio
        datos_predio = {
            "nombre_predio": datos_completos.get("group_sp9ki08/nombre_predio"),
            "ubicacion_predio": {
                "latitud": float(ubicacion_raw[0]) if len(ubicacion_raw) > 0 else None,
                "longitud": float(ubicacion_raw[1]) if len(ubicacion_raw) > 1 else None,
                "altitud": float(ubicacion_raw[2]) if len(ubicacion_raw) > 2 else None,
                "precision": float(ubicacion_raw[3]) if len(ubicacion_raw) > 3 else None
            },
            "departamento": datos_completos.get("group_sp9ki08/departamento_encuesta"),
            "municipio": datos_completos.get("group_sp9ki08/municipio_encuesta_002"),
            "vereda": datos_completos.get("group_sp9ki08/vereda")
        }
        
        # Preparar datos del núcleo familiar
        nucleo_familiar = []
        if "group_zm3rr83/group_bz3ok18" in datos_completos and isinstance(datos_completos["group_zm3rr83/group_bz3ok18"], list):
            for integrante in datos_completos["group_zm3rr83/group_bz3ok18"]:
                nucleo_familiar.append({
                    "tipo_integrante": integrante.get("group_zm3rr83/group_bz3ok18/tipo_integrante"),
                    "sexo_integrante": integrante.get("group_zm3rr83/group_bz3ok18/sexo_integrante"),
                    "edad_integrante": integrante.get("group_zm3rr83/group_bz3ok18/edad_integrante"),
                    "nivel_escolaridad": integrante.get("group_zm3rr83/group_bz3ok18/nivel_escolaridad"),
                    "grupo_etnico": integrante.get("group_zm3rr83/group_bz3ok18/grupo_etnico"),
                    "ocupacion_actual": integrante.get("group_zm3rr83/group_bz3ok18/ocupacion_actual")
                })
        
        # Construir el objeto para el servicio
        datos_encuesta = {
            "encuestador": {
                "cedula": cedula_encuestador
            },
            "encuestado": datos_encuestado,
            "predio": datos_predio,
            "nucleo_familiar": nucleo_familiar,
            "_attachments": datos_completos.get("_attachments", [])
        }
        
        # Procesar la encuesta
        resultado = encuesta_service.insertar_encuesta_completa(datos_encuesta)
        
        if "error" in resultado:
            return jsonify(resultado), 400
             
        return jsonify({
            "message": "Datos procesados correctamente",
            "encuesta_id": resultado.get("encuesta_id"),
            "imagen_id": resultado.get("imagen_id")
        }), 201
        
    except Exception as e:
        print(f"Error en el procesamiento: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({"error": "Error interno del servidor", "detalles": str(e)}), 500
    
# Ruta de prueba para ver que el servidor esté corriendo
@encuesta_bp.route('/')
def index():
    return 'Servidor Flask funcionando correctamente por el equipo de SiembraPacifico los mas asperos del pedazo ', 200