#servicios/imagen_service.py
import requests
from os.path import basename
from Modelo.foto_documentoModel import FotoDocumentoModel
from Utiles.subir_fotos import S3Uploader
from config.database import get_db

class ImagenService:
    def __init__(self):
        self.uploader = S3Uploader()
        self.foto_model = FotoDocumentoModel()
        
    def procesar_documento_encuestado(self, encuestado_id, foto_delantera_data, foto_trasera_data):
        """
        Procesa ambas fotos y actualizar la bd
        """
        # Subir a S3
        s3_url_delantera = self._subir_foto_s3(encuestado_id, foto_delantera_data, "delantera")
        s3_url_trasera = self._subir_foto_s3(encuestado_id, foto_trasera_data, "trasera")
        
        # Guardar en coleccion foto_documento
        foto_doc_id = self.foto_model.crear_foto_documento(
        persona_id=encuestado_id,
        s3_url_delantera=s3_url_delantera,
        s3_url_trasera=s3_url_trasera
        )
        
        return foto_doc_id
    
    def _subir_foto_s3(self, encuestado_id, image_data, tipo_foto):
        """
        Sube una imagen a S3 y retorna su URL
        """
        if not image_data:
            return None

        filename = basename (f"{encuestado_id}_{tipo_foto}.jpg")
        s3_key = f"kobo-images/{encuestado_id}/{filename}"
        
        s3_url = self.uploader.subir_foto(
            file_bytes=image_data,
            object_name=s3_key,
            content_type="image/jpeg"
        )
        return s3_url