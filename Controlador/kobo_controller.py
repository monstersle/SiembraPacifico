# Controlador/kobo_controller.py

import os
import traceback
from Servicios.imagen_service import ImagenService
from Servicios.encuesta_service import EncuestaService
from flask import Blueprint, request, jsonify
import json

# Definir el blueprint
encuesta_bp = Blueprint('encuesta_bp', __name__)
encuesta_service = EncuestaService()
imagen_service = ImagenService()

# Endpoint para recibir los datos de las encuestas de KoboToolbox
@encuesta_bp.route('/recibir-datos-kobo', methods=['POST'])
def recibir_datos():
    gpdb = 'group_datos_basicos'
    gpc1 = 'group_capitulo1'
    gpc2 = 'group_capitulo2'
    
    try:
        
        #with open('test/test_data.json', encoding='utf-8') as f: # para preubas en local
            # Obtener los datos JSON recibidos
        datos = request.get_json(force=True)
            #datos = json.load(f)
        print("Datos recibidos:", json.dumps(datos, indent=4, ensure_ascii=False))
    except Exception as e:
        return jsonify({"error": "No se pudo interpretar el cuerpo como JSON", "detalles": str(e)}), 400

    try:
        
        #Mapeo de encuestador
        cedula_encuestador = datos.get(f"{gpdb}/cedula_encuestador")
        
        # Obtener la clave valida para el municipio de la encuesta
        municipio_key = [  # podria ir en utilidades
            f"{gpdb}/municipio_encuesta_001", 
            f"{gpdb}/municipio_encuesta_002", 
            f"{gpdb}/municipio_encuesta_003", 
            f"{gpdb}/municipio_encuesta_004"]

        def primer_mun_no_null(datos, municipio_key): # podria ir en utilidades
            """
            Retorna la primera clave de municipio con valor no nulo
            o None si ninguna existe.
            """
            for key in municipio_key:
                if datos.get(key) is not None:
                    return key
                else:
                    print(f"El campo {key} es nulo")
            return None

        municipio = primer_mun_no_null(datos, municipio_key)
        # Mapeo de encuestado
        datos_filtrados_encuestado = {
            "departamento_encuesta": datos.get(f"{gpdb}/departamento_encuesta"),
            "municipio_encuesta": datos.get((municipio)),
            "vereda": datos.get(f"{gpdb}/vereda"),
            "tipo_territorio_encuesta": datos.get(f"{gpdb}/tipo_territorio_encuesta"),
            "nombre_territorio_encuesta": datos.get(f"{gpdb}/nombre_territorio_encuesta"),
            "nombres_encuestado": datos.get(f"{gpc1}/nombres_encuestado"),
            "apellidos_encuestado": datos.get(f"{gpc1}/apellidos_encuestado"),
            "tipo_documento": datos.get(f"{gpc1}/tipo_documento"),
            "numero_documento": datos.get(f"{gpc1}/numero_documento"),
            "estado_civil": datos.get(f"{gpc1}/estado_civil"),
            "telefono_encuestado": datos.get(f"{gpc1}/telefono_encuestado"),
            "correo_encuestado": datos.get(f"{gpc1}/correo_encuestado"),
            "num_integrantes": datos.get(f"{gpc1}/num_integrantes"),
        }
        
        
        def get_attachment_url(filename):  # podria ir en utilidades
            if not filename or "_attachments" not in datos:
                return None
            
            for att in datos["_attachments"]:
                att_filename = os.path.basename(att["filename"])
                if att_filename == filename or att_filename == os.path.basename(filename):                    
                # Devuelve la primera URL disponible:
                    url = (
                        att.get('download_url') or          # Original
                        att.get('download_large_url') or    # Large
                        att.get('download_medium_url') or   # Medium
                        att.get('download_small_url')       # Small
                    )
                    return url
                print(f"No se encontró URL para el archivo: {filename}")
            return None
        
        # Obtener nombres de archivos
        foto_delantera_filename = datos.get(f"{gpc1}/group_foto_documento/foto_delantera")
        foto_trasera_filename = datos.get(f"{gpc1}/group_foto_documento/foto_trasera")

        # Obtener URLs desde _attachments
        foto_delantera_url = get_attachment_url(foto_delantera_filename)
        foto_trasera_url = get_attachment_url(foto_trasera_filename)

        print("URL delantera:", foto_delantera_url)
        print("URL trasera:", foto_trasera_url)
        # Procesar imágenes a través del servicio
        foto_doc_id = None
        if foto_delantera_url or foto_trasera_url: 
            id_encuestado = datos_filtrados_encuestado.get("numero_documento")   
            print("ID encuestado es :", id_encuestado)        
            foto_doc_id = imagen_service.procesar_documento_encuestado(
                id_encuestado,
                foto_delantera_url=foto_delantera_url,
                foto_trasera_url=foto_trasera_url
            )
        else:
            print("No se encontraron imágenes para procesar.")


        # Mapeo del predio
        ubicacion_raw = datos.get(f"{gpdb}/ubicacion_predio", "").split()
        datos_filtrados_predio = {
            "nombre_predio": datos.get(f"{gpdb}/nombre_predio"),
            "ubicacion_predio": {
                "latitud": float(ubicacion_raw[0]) if len(ubicacion_raw) > 0 else None,
                "longitud": float(ubicacion_raw[1]) if len(ubicacion_raw) > 1 else None,
                "altitud": float(ubicacion_raw[2]) if len(ubicacion_raw) > 2 else None,
                "precision": float(ubicacion_raw[3]) if len(ubicacion_raw) > 3 else None
            },
            "num_predios": datos.get(f"{gpc2}/num_predios"),
        }

        # Mapeo del núcleo de predios
        nucleo_predios = []
        actividades_productivas = []
        if f"{gpc2}/group_informacion_predio" in datos and isinstance(datos[f"{gpc2}/group_informacion_predio"], list):
            for predio in datos[f"{gpc2}/group_informacion_predio"]:
                nucleo_predios.append({
                    "nombre_predio": predio.get(f"{gpc2}/group_informacion_predio/nombre_predio_001"),
                    "cercano_a": predio.get(f"{gpc2}/group_informacion_predio/cercano_a"),
                    "minas_predio": predio.get(f"{gpc2}/group_informacion_predio/minas_predio"),
                    "tenencia_predio": predio.get(f"{gpc2}/group_informacion_predio/tenencia_predio"),
                    "documento_predio": predio.get(f"{gpc2}/group_informacion_predio/documento_predio"),
                    "vive_predio": predio.get(f"{gpc2}/group_informacion_predio/vive_predio"),
                    "frecuencia_predio": predio.get(f"{gpc2}/group_informacion_predio/frecuencia_predio"),
                    "dias_frecuencia": predio.get(f"{gpc2}/group_informacion_predio/dias_frecuencia"),
                    "unidad_medida_predio": predio.get(f"{gpc2}/group_informacion_predio/group_area_predio/unidad_medida_predio"),
                    "area_predio": predio.get(f"{gpc2}/group_informacion_predio/group_area_predio/area_predio"),
                    "uso_predio": predio.get(f"{gpc2}/group_informacion_predio/uso_predio"),
                    "porcentaje_productivo": predio.get(f"{gpc2}/group_informacion_predio/group_porcentaje_uso/porcentaje_productivo"),
                    "relieve_predio": predio.get(f"{gpc2}/group_informacion_predio/relieve_predio"),
                    "predio_afectado_por": predio.get(f"{gpc2}/group_informacion_predio/predio_afectado_por"),
                    "bosques_predio": predio.get(f"{gpc2}/group_informacion_predio/bosques_predio"),
                    "recursos_bosques": predio.get(f"{gpc2}/group_informacion_predio/recursos_bosques"),
                    "madera_predio": predio.get(f"{gpc2}/group_informacion_predio/madera_predio"),
                    "especies_madera": predio.get(f"{gpc2}/group_informacion_predio/indique_especies_madera"),
                    "fauna_predio": predio.get(f"{gpc2}/group_informacion_predio/fauna_predio"),
                    "especies_fauna": predio.get(f"{gpc2}/group_informacion_predio/indique_especies_fauna"),
                    "agua_predio": predio.get(f"{gpc2}/group_informacion_predio/agua_predio"),
                    "calidad_agua": predio.get(f"{gpc2}/group_informacion_predio/calidad_agua"),
                    "num_actividades": predio.get(f"{gpc2}/group_informacion_predio/group_area_productiva/num_actividades")
                })

                # Mapeo de actividades
                actividades_key = f"{gpc2}/group_informacion_predio/group_area_productiva/group_informacion_actividad"
                if actividades_key in predio and isinstance(predio[actividades_key], list):
                    for actividad in predio[actividades_key]:
                        actividades_productivas.append({
                            "actividad_predio": actividad.get(f"{actividades_key}/actividad_predio"),
                            "area_actividad": actividad.get(f"{actividades_key}/area_actividad"),
                            "comprador_actividad": actividad.get(f"{actividades_key}/comprador_actividad"),
                            "etapa_actividad": actividad.get(f"{actividades_key}/etapa_actividad"),
                            "tiempo_actividad": actividad.get(f"{actividades_key}/tiempo_actividad"),
                            "unidades_actividad": actividad.get(f"{actividades_key}/unidades_actividad"),
                            "registros_produccion": actividad.get(f"{actividades_key}/registros_produccion"),
                            "ventas_actividad": actividad.get(f"{actividades_key}/ventas_actividad"),
                            "desarrollo_actividad": actividad.get(f"{actividades_key}/desarrollo_actividad"),
                        })
        
        gpcgi= f"{gpc1}/group_integrante"

        def obtener_gp_etnico(integrante, gpcgi): # podria ir en utilidades
            """
            Retorna el grupo étnico del encuestado, porque esta la parte otro.
            """
            grupo_etnico = integrante.get(f"{gpcgi}/grupo_etnico")
            if grupo_etnico == "otro":
                return integrante.get(f"{gpcgi}/otro_grupo_etnico")
            else:
                print("selecciono grupo etnico")
                return grupo_etnico
        
        # Mapeo del núcleo familiar
        nucleo_familiar = []
        if gpcgi in datos and isinstance(datos[gpcgi], list):
            for integrante in datos[gpcgi]:
                grupo_etnico = obtener_gp_etnico(integrante, gpcgi)
                nucleo_familiar.append({
                    "tipo_integrante": integrante.get(f"{gpcgi}/tipo_integrante"),
                    "otro_tipo_integrante": integrante.get(f"{gpcgi}/otro_tipo_integrante"), # aqui tambien va una validacion por ende se que se puede reutilizar esa logica en varias partes
                    "sexo_integrante": integrante.get(f"{gpcgi}/sexo_integrante"),
                    "edad_integrante": integrante.get(f"{gpcgi}/edad_integrante"),
                    "leer_escribir": integrante.get(f"{gpcgi}/leer_escribir"),
                    "nivel_escolaridad": integrante.get(f"{gpcgi}/nivel_escolaridad"),
                    "estudia_actualmente": integrante.get(f"{gpcgi}/estudia_actualmente"),
                    "recibe_ingreso": integrante.get(f"{gpcgi}/recibe_ingreso"),
                    "cual_ingreso": integrante.get(f"{gpcgi}/cual_ingreso"),
                    "embarazo_lactando": integrante.get(f"{gpcgi}/embarazo_lactando"),
                    "tiene_discapacidad": integrante.get(f"{gpcgi}/tiene_discapacidad"),
                    "tipo_discapacidad": integrante.get(f"{gpcgi}/tipo_discapapacidad"),
                    "grupo_etnico": grupo_etnico,
                    "ocupacion_actual": integrante.get(f"{gpcgi}/ocupacion_actual")
                })

        datos_encuesta = {
            "encuestador": {
                "cedula_encuestador": cedula_encuestador
            },
            "encuestado": datos_filtrados_encuestado,
            "predio": datos_filtrados_predio,
            "nucleo_familiar": nucleo_familiar,
            "foto_doc_id": foto_doc_id,
            "nucleo_predios": nucleo_predios,
            "actividades_productivas": actividades_productivas
        }
        # Guardar datos en MongoDB
        resultado = encuesta_service.insertar_encuesta_completa(datos_encuesta)
        
        
        if "error" in resultado:
            if resultado.get("tipo") == "validacion":
                return jsonify(resultado), 400
            else:
                print("linea 79")
                print(traceback.format_exc())
                return jsonify(resultado), 500
                
        return jsonify(resultado), 201
    except Exception as e:
        print("linea 103")
        print(traceback.format_exc())
        return jsonify({"error": "Error interno del servidor", "detalles": str(e)}), 500

# Ruta de prueba para ver que el servidor esté corriendo
@encuesta_bp.route('/')
def index():
    return 'Servidor Flask funcionando correctamente por el equipo de SiembraPacifico los mas asperos del pedazo ', 200
