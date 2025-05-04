# Controlador/kobo_controller.py

import os
import traceback
from Servicios.imagen_service import ImagenService
from Servicios.encuesta_service import EncuestaService
from pymongo import MongoClient
from flask import Blueprint, request, jsonify
import json
import requests

# Definir el blueprint
encuesta_bp = Blueprint('encuesta_bp', __name__)
encuesta_service = EncuestaService()
imagen_service = ImagenService()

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
        
        # Función para obtener la URL de una imagen adjunta
        def get_attachment_url(filename):
            if not filename or "_attachments" not in datos:
                return None
                
            print(f"Buscando archivo adjunto: {filename}")
            for att in datos["_attachments"]:
                # Comparamos solo el nombre base del archivo
                att_filename = os.path.basename(att["filename"])
                if att_filename == filename or att_filename == os.path.basename(filename):
                    # Devuelve la primera URL disponible en este orden:
                    url = (
                        att.get('download_url') or          # Original
                        att.get('download_large_url') or    # Large
                        att.get('download_medium_url') or   # Medium
                        att.get('download_small_url')       # Small
                    )
                    print(f"Encontrado archivo {filename}, URL: {url}")
                    return url
            print(f"No se encontró URL para el archivo: {filename}")
            return None
        
        # Obtener nombres de archivos
        foto_delantera_filename = datos.get("group_zm3rr83/group_si4by02/foto_delantera")
        foto_trasera_filename = datos.get("group_zm3rr83/group_si4by02/foto_trasera")

        # Obtener URLs desde _attachments
        foto_delantera_url = get_attachment_url(foto_delantera_filename)
        foto_trasera_url = get_attachment_url(foto_trasera_filename)

        print("URL delantera:", foto_delantera_url)
        print("URL trasera:", foto_trasera_url)
        
        # Primero procesamos las imágenes
        foto_doc_id = None
        if foto_delantera_url or foto_trasera_url: 
            id_encuestado = datos_filtrados_encuestado.get("numero_documento")
            if not id_encuestado:
                print("No se pudo obtener el ID del encuestado para procesar las imágenes")
            else:
                print(f"Procesando imágenes para el encuestado con ID: {id_encuestado}")
                try:
                    foto_doc_id = imagen_service.procesar_documento_encuestado(
                        id_encuestado,
                        foto_delantera_url=foto_delantera_url,
                        foto_trasera_url=foto_trasera_url
                    )
                    print(f"Resultado del procesamiento de imágenes: {foto_doc_id}")
                except Exception as img_error:
                    print(f"Error al procesar imágenes: {str(img_error)}")
                    print(traceback.format_exc())
        else:
            print("No se encontraron imágenes para procesar")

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
        if "group_zm3rr83/group_bz3ok18" in datos and isinstance(datos["group_zm3rr83/group_bz3ok18"], list):
            for integrante in datos["group_zm3rr83/group_bz3ok18"]:
                nucleo_familiar.append({
                    "tipo_integrante": integrante.get("group_zm3rr83/group_bz3ok18/tipo_integrante"),
                    "otro_tipo_integrante": integrante.get("group_zm3rr83/group_bz3ok18/otro_tipo_integrante"),
                    "sexo_integrante": integrante.get("group_zm3rr83/group_bz3ok18/sexo_integrante"),
                    "edad_integrante": integrante.get("group_zm3rr83/group_bz3ok18/edad_integrante"),
                    "leer_escribir": integrante.get("group_zm3rr83/group_bz3ok18/leer_escribir"),
                    "nivel_escolaridad": integrante.get("group_zm3rr83/group_bz3ok18/nivel_escolaridad"),
                    "estudia_actualmente": integrante.get("group_zm3rr83/group_bz3ok18/estudia_actualmente"),
                    "recibe_ingreso": integrante.get("group_zm3rr83/group_bz3ok18/recibe_ingreso"),
                    "tiene_discapacidad": integrante.get("group_zm3rr83/group_bz3ok18/tiene_discapacidad"),
                    "grupo_etnico": integrante.get("group_zm3rr83/group_bz3ok18/grupo_etnico"),
                    "ocupacion_actual": integrante.get("group_zm3rr83/group_bz3ok18/ocupacion_actual")
                })

        # Construir el objeto completo para guardar
        datos_encuesta = {
            "encuestador": {
                "cedula_encuestador": cedula_encuestador
            },
            "encuestado": datos_filtrados_encuestado,
            "predio": datos_filtrados_predio,
            "nucleo_familiar": nucleo_familiar,
            "foto_doc_id": foto_doc_id 
        }
        
        # Guardar datos en MongoDB
        print("Guardando encuesta en la base de datos...")
        resultado = encuesta_service.insertar_encuesta_completa(datos_encuesta)
        
        # Verificar resultado
        if resultado is None:
            print("Error: No se recibió respuesta del servicio de encuestas")
            return jsonify({"error": "Error interno del servidor", "detalles": "No hay respuesta del servicio"}), 500
            
        if isinstance(resultado, dict) and "error" in resultado:
            if resultado.get("tipo") == "validacion":
                print(f"Error de validación: {resultado}")
                return jsonify(resultado), 400
            else:
                print(f"Error de servidor: {resultado}")
                print(traceback.format_exc())
                return jsonify(resultado), 500
                
        print(f"Encuesta guardada exitosamente: {resultado}")
        return jsonify(resultado), 201
        
    except Exception as e:
        print(f"Error no manejado: {str(e)}")
        print(traceback.format_exc())
        return jsonify({"error": "Error interno del servidor", "detalles": str(e)}), 500

# Ruta de prueba para ver que el servidor esté corriendo
@encuesta_bp.route('/')
def index():
    return 'Servidor Flask funcionando correctamente por el equipo de SiembraPacifico los mas asperos del pedazo', 200