# Controlador/kobo_controller.py

from Servicios.encuesta_service import EncuestaService
from pymongo import MongoClient
from flask import Blueprint, request, jsonify
import json
import requests

# Definir el blueprint
encuesta_bp = Blueprint('encuesta_bp', __name__)
encuesta_service = EncuestaService()

# Endpoint para recibir los datos de las encuestas de KoboToolbox
@encuesta_bp.route('/recibir-datos-kobo', methods=['POST'])
def recibir_datos():
    try:
        # Obtener los datos JSON recibidos
        datos = request.get_json(force=True)
        print("Datos recibidos:", json.dumps(datos, indent=4, ensure_ascii=False))
    except Exception as e:
        return jsonify({"error": "No se pudo interpretar el cuerpo como JSON", "detalles": str(e)}), 400

    try:
        #Mapeo de encuestador
        cedula_encuestador = datos.get("group_sp9ki08/cedula_encuestador")
        
        # Mapeo de encuestado
        datos_filtrados_encuestado = {
            "departamento_encuesta": datos.get("group_sp9ki08/departamento_encuesta"),
            "municipio_encuesta": datos.get("group_sp9ki08/municipio_encuesta_002"),
            "vereda": datos.get("group_sp9ki08/vereda"),
            "tipo_territorio_encuesta": datos.get("group_sp9ki08/tipo_territorio_encuesta"),
            "nombre_territorio_encuesta": datos.get("group_sp9ki08/nombre_territorio_encuesta"),
            "nombres_encuestado": datos.get("group_zm3rr83/nombres_encuestado"),
            "apellidos_encuestado": datos.get("group_zm3rr83/apellidos_encuestado"),
            "tipo_documento": datos.get("group_zm3rr83/tipo_documento"),
            "numero_documento": datos.get("group_zm3rr83/numero_documento"),
            "estado_civil": datos.get("group_zm3rr83/estado_civil"),
            "telefono_encuestado": datos.get("group_zm3rr83/telefono_encuestado"),
            "correo_encuestado": datos.get("group_zm3rr83/correo_encuestado"),
            "num_integrantes": datos.get("group_zm3rr83/num_integrantes"),
        }
        
        #Mapeo  URLs de las fotos del documento
        foto_delantera_url = datos.get("group_zm3rr83/group_si4by02/foto_delantera")
        foto_trasera_url = datos.get("group_zm3rr83/group_si4by02/foto_trasera")
        
        # Descargar el contenido binario de las imágenes y las luego las pasa al servicio
        foto_delantera_data = requests.get(foto_delantera_url).content if foto_delantera_url else None
        foto_trasera_data = requests.get(foto_trasera_url).content if foto_trasera_url else None

        # Mapeo del predio
        ubicacion_raw = datos.get("group_sp9ki08/ubicacion_predio", "").split()
        datos_filtrados_predio = {
            "nombre_predio": datos.get("group_sp9ki08/nombre_predio"),
            "ubicacion_predio": {
                "latitud": float(ubicacion_raw[0]) if len(ubicacion_raw) > 0 else None,
                "longitud": float(ubicacion_raw[1]) if len(ubicacion_raw) > 1 else None,
                "altitud": float(ubicacion_raw[2]) if len(ubicacion_raw) > 2 else None,
                "precision": float(ubicacion_raw[3]) if len(ubicacion_raw) > 3 else None
            }
        }

        # Mapeo del núcleo familiar
        nucleo_familiar = []

        # Verificar si existe la clave group_zm3rr83/group_bz3ok18
        if "group_zm3rr83/group_bz3ok18" in datos:
            # Si es una lista (múltiples integrantes)
            if isinstance(datos["group_zm3rr83/group_bz3ok18"], list):
                for integrante in datos["group_zm3rr83/group_bz3ok18"]:
                    nucleo_familiar.append({
                        "tipo_integrante": integrante.get("tipo_integrante"),
                        "otro_tipo_integrante": integrante.get("otro_tipo_integrante"),
                        "sexo_integrante": integrante.get("sexo_integrante"),
                        "edad_integrante": integrante.get("edad_integrante"),
                        "leer_escribir": integrante.get("leer_escribir"),
                        "nivel_escolaridad": integrante.get("nivel_escolaridad"),
                        "estudia_actualmente": integrante.get("estudia_actualmente"),
                        "recibe_ingreso": integrante.get("recibe_ingreso"),
                        "tiene_discapacidad": integrante.get("tiene_discapacidad"),
                        "grupo_etnico": integrante.get("grupo_etnico"),
                        "ocupacion_actual": integrante.get("ocupacion_actual")
                    })
            # Si es un diccionario (un solo integrante)
            elif isinstance(datos["group_zm3rr83/group_bz3ok18"], dict):
                integrante = datos["group_zm3rr83/group_bz3ok18"]
                nucleo_familiar.append({
                    "tipo_integrante": integrante.get("tipo_integrante"),
                    "otro_tipo_integrante": integrante.get("otro_tipo_integrante"),
                    "sexo_integrante": integrante.get("sexo_integrante"),
                    "edad_integrante": integrante.get("edad_integrante"),
                    "leer_escribir": integrante.get("leer_escribir"),
                    "nivel_escolaridad": integrante.get("nivel_escolaridad"),
                    "estudia_actualmente": integrante.get("estudia_actualmente"),
                    "recibe_ingreso": integrante.get("recibe_ingreso"),
                    "tiene_discapacidad": integrante.get("tiene_discapacidad"),
                    "grupo_etnico": integrante.get("grupo_etnico"),
                    "ocupacion_actual": integrante.get("ocupacion_actual")
                })
            # Si los datos están aplanados (otra posible estructura)
            else:
                # Crear un diccionario para almacenar los valores
                integrante = {}
                for key, value in datos.items():
                    if key.startswith("group_zm3rr83/group_bz3ok18/"):
                        campo = key.replace("group_zm3rr83/group_bz3ok18/", "")
                        integrante[campo] = value
                
                if integrante:  # Solo si encontramos algún dato
                    nucleo_familiar.append(integrante)

            datos_encuesta = {
                "encuestador": {
                    "cedula_encuestador": cedula_encuestador
                },
                "encuestado": datos_filtrados_encuestado,
                "predio": datos_filtrados_predio,
                "nucleo_familiar": nucleo_familiar,
                #"_attachments": datos.get("_attachments", []),
                "foto_delantera_data": foto_delantera_data,
                "foto_trasera_data": foto_trasera_data
            }
            # Guardar datos en MongoDB
            resultado = encuesta_service.insertar_encuesta_completa(datos_encuesta)
            
            
            if "error" in resultado:
                if resultado.get("tipo") == "validacion":
                    return jsonify(resultado), 400
                else:
                    print("linea 79")
                    return jsonify(resultado), 500
                    
            return jsonify(resultado), 201
    except Exception as e:
        print("linea 103")
        return jsonify({"error": "Error interno del servidor", "detalles": str(e)}), 500

# Ruta de prueba para ver que el servidor esté corriendo
@encuesta_bp.route('/')
def index():
    return 'Servidor Flask funcionando correctamente por el equipo de SiembraPacifico los mas asperos del pedazo ', 200