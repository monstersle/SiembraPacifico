from flask import jsonify
from config.database import get_db
from Modelo.encuestadorModel import EncuestadorModel
from Modelo.encuestadoModel import EncuestadoModel
from Modelo.predioModel import PredioModel
from Modelo.nucleo_familiarModel import NucleoFamiliarModel
from Modelo.foto_documentoModel import FotoDocumentoModel

import requests
from bson.objectid import ObjectId
from bson.binary import Binary

class EncuestaService:
    def __init__(self):
        # Inicializamos los modelos
        self.encuestador_model = EncuestadorModel()
        self.encuestado_model = EncuestadoModel()
        self.predio_model = PredioModel()
        self.nf_model = NucleoFamiliarModel()
        self.foto_documento_model = FotoDocumentoModel()
        
        # Obtenemos la conexión a la base de datos
        self.db = get_db()
        self.client = self.db.client  # Accedemos al cliente desde la conexión
        self.fdoc =self.db["imagenes"] # Obtenemos el sistema de archivos GridFS

    def insertar_encuesta_completa(self, datos_encuesta: dict):
        encuesta_id = None
        file_id = None

        try:
            # Iniciamos sesión para la transacción
            with self.client.start_session() as session:
                with session.start_transaction():
                    # 1. Procesar encuestador
                    encuestador_data = datos_encuesta["encuestador"]
                    cedula_encuestador = encuestador_data.get("cedula_encuestador")

                    encuestador_existente = self.encuestador_model.buscar_por_cedula(cedula_encuestador)
                    if not encuestador_existente: #No es necesario
                        raise ValueError(f"El encuestador con cédula {cedula_encuestador} no está registrado.")
                    
                    id_encuestador = encuestador_existente["_id"]
                    
                    # 2. Procesar encuestado
                    encuestado_data = datos_encuesta["encuestado"]
                    encuestado_data["id_encuestador"] = id_encuestador
                    res_encuestado = self.encuestado_model.insertar(encuestado_data, session)
                    id_encuestado = res_encuestado.inserted_id
                    encuesta_id = id_encuestado

                    # 3. Procesar predio
                    predio_data = datos_encuesta["predio"]
                    predio_data["id_encuestado"] = id_encuestado
                    self.predio_model.insertar(predio_data, session)

                    # 4. Procesar núcleo familiares
                    for miembro in datos_encuesta.get("nucleo_familiar", []):
                        miembro["id_encuestado"] = id_encuestado
                        self.nf_model.insertar(miembro, session)

                    # 5. Actualizar contador del encuestador
                    self.encuestador_model.incrementar_conteo(cedula_encuestador, session)
                    print(f"Encuesta insertada con ID: {encuesta_id}")

            # 6. Procesar imágenes del documento (delantera y trasera)
            foto_delantera_url = datos_encuesta.get("foto_delantera_url")
            foto_trasera_url = datos_encuesta.get("foto_trasera_url")
            adjuntos = datos_encuesta.get("_attachments", [])
            
            def obtener_imagen_binaria(url):
                try:
                    if not url or not isinstance(url, str):
                        print(f"URL inválida: {url}, tipo: {type(url)}")
                        return None
                        
                    # Buscar el adjunto correspondiente a la URL o nombre de archivo
                    attachment = None
                    for a in adjuntos:
                        # Verificar si la URL coincide con la URL de descarga
                        if a.get("download_url") == url:
                            attachment = a
                            break
                            
                        # Si no hay coincidencia directa, verificar si coincide con el nombre del archivo
                        if url in a.get("filename", ""):
                            attachment = a
                            break
                            
                    if not attachment:
                        print(f"No se encontró adjunto para: {url}")
                        return None
                        
                    # Obtener la URL de descarga real
                    download_url = attachment.get("download_url")
                    if not download_url:
                        print(f"No hay URL de descarga en el adjunto: {attachment}")
                        return None
                    
                    # Añadir autenticación a la solicitud
                    headers = {
                        "Authorization": "Token 1e200d4b8bad02603809398b57b58cbb5341a203" 
                    }
                    
                    response = requests.get(download_url, headers=headers)
                    response.raise_for_status()
                    return {
                        "filename": attachment["filename"],
                        "contentType": attachment["mimetype"],
                        "data": Binary(response.content)
                    }    
                except Exception as e:
                    print(f"Error al descargar imagen desde {url}: {e}")
                    return None
        
            foto_delantera = obtener_imagen_binaria(foto_delantera_url) if foto_delantera_url else None
            foto_trasera = obtener_imagen_binaria(foto_trasera_url) if foto_trasera_url else None
            
            if foto_delantera or foto_trasera:
                self.foto_documento_model.guardar_fotos(id_encuestado, foto_delantera, foto_trasera)
            
        except Exception as e:
            return {"error": f"Error interno al procesar encuesta: {str(e)}", "tipo": "servidor"}