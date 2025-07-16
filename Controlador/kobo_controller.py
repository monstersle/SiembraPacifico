# Controlador/kobo_controller.py

import os
import traceback
#from Servicios.imagen_service import ImagenService
from Servicios.encuesta_service import EncuestaService
from flask import Blueprint, request, jsonify
import json
from Modelo.encuestadoModel import EncuestadoModel
from Modelo.encuestadorModel import EncuestadorModel
#from Modelo.foto_documentoModel import FotoDocumentoModel
from Modelo.predioModel import PredioModel
from Modelo.integrantesModel import IntegrantesModel
from Modelo.actividadModel import ActividadModel
from Modelo.actividad_generalModel import ActividadGeneralModel
from Modelo.predio_generalModel import PredioGeneralModel
from Modelo.ViviendaModel import viviendaModel
from Modelo.economia_familiarModel import EconomiaFamiliarModel
from Modelo.nucleo_familiarModel import NucleoFamiliarModel


# Definir el blueprint
encuesta_bp = Blueprint('encuesta_bp', __name__)
encuesta_service = EncuestaService()
#imagen_service = ImagenService()
encuestado_model = EncuestadoModel()
encuestador_model = EncuestadorModel()
#foto_documento_model = FotoDocumentoModel()
#foto_documento_model = FotoDocumentoModel()
predio_model = PredioModel()
integrantes_model = IntegrantesModel()
actividad_productiva = ActividadModel()
actividad_general = ActividadGeneralModel()
predio_general = PredioGeneralModel()

vivienda_model = viviendaModel()
economia_familiar_model = EconomiaFamiliarModel()	
nucleo_familiar_model = NucleoFamiliarModel()

# Endpoint para recibir los datos de las encuestas de KoboToolbox
@encuesta_bp.route('/recibir-datos-kobo', methods=['POST'])
def recibir_datos():
    
    try:
        
        datos = request.get_json(force=True)
        print("Datos recibidos:", json.dumps(datos, indent=4, ensure_ascii=False))
    except Exception as e:
        return jsonify({"error": "No se pudo interpretar el cuerpo como JSON", "detalles": str(e)}), 400

    try:
        
        cedula_encuestador = encuestador_model.mapeo_encuestador(datos)
        datos_filtrados_encuestado = encuestado_model.mapeo_encuestado(datos)
        #datos_foto = foto_documento_model.mapeo_foto_documento(datos)
        
        
        
        datos_filtrados_predio = predio_model.mapeo_predio(datos)
        datos_filtrados_nucleo_familiar = nucleo_familiar.mapeo_nucleo_familiar(datos)
        datos_filtrados_nucleo_predios, datos_filtrados_actividades_productivas = predio_model.mapeo_nucleo_predios(datos)
        datos_filtrados_vivienda = vivienda_model.mapeo_vivienda(datos)
        datos_filtrados_economia_familiar = economia_familiar_model.mapeo_economia_familiar(datos)
        
        
        
        datos_filtrados_actividades_general = actividad_general.mapeo_actividad_general(datos)
        
        #print("URL delantera:", datos_foto["foto_delantera"])
        #print("URL trasera:", datos_foto["foto_trasera"])
        # Procesar imágenes a través del servicio
        """foto_doc_id = None

        if datos_foto["foto_delantera"] or datos_foto["foto_trasera"]: 
            id_encuestado = datos_filtrados_encuestado.get("numero_documento")   
            print("####====ID encuestado es :", id_encuestado)        
            foto_doc_id = imagen_service.procesar_documento_encuestado(
                id_encuestado,
                foto_delantera_url=datos_foto["foto_delantera"],
                foto_trasera_url=datos_foto["foto_trasera"],
            )
        else:
            print("No se encontraron imágenes para procesar.")"""

        datos_encuesta = {
            "encuestador": cedula_encuestador,
            "encuestado": datos_filtrados_encuestado, 
            
            
            "predio": datos_filtrados_predio,
            "nucleo_familiar": datos_filtrados_nucleo_familiar,
            #"foto_doc_id": foto_doc_id,
            "nucleo_predios": datos_filtrados_nucleo_predios,
            "vivienda": datos_filtrados_vivienda,
            "actividades_general": datos_filtrados_actividades_general,
            
            
            
            
            
            
            "economia_familiar": datos_filtrados_economia_familiar
            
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
