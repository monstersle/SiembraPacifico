#servicios/imagen_service.py
import os
import traceback
from io import BytesIO
from Modelo.foto_documentoModel import FotoDocumentoModel
from Utiles.subir_fotos import S3Uploader
from urllib.parse import urlparse
import requests


class ImagenService:
    def __init__(self):
        self.uploader = S3Uploader()
        self.foto_model = FotoDocumentoModel()
        self.kobo_token = os.getenv('KOBO_TOKEN')
        self.kobo_headers = {
            'Authorization': f'Token {self.kobo_token}',
            'Accept': 'application/json'
        }

    def procesar_documento_encuestado(self, id_encuestado, foto_delantera_url=None, foto_trasera_url=None):
        """
        Procesa ambas fotos y actualiza la bd
        """
        try:
            print(f"Procesando documento para encuestado: {id_encuestado}")
            
            s3_url_delantera = self._descargar_y_subir_foto_kobo(
                id_encuestado, 
                foto_delantera_url, 
                "delantera"
            ) if foto_delantera_url else None
            
            s3_url_trasera = self._descargar_y_subir_foto_kobo(
                id_encuestado, 
                foto_trasera_url, 
                "trasera"
            ) if foto_trasera_url else None
            
            if not any([s3_url_delantera, s3_url_trasera]):
                print("No se pudo subir ninguna imagen a S3")
                return None
            
            # Crear registro en la base de datos
            doc_id = self.foto_model.crear_foto_documento(
                id_encuestado=id_encuestado,
                s3_url_delantera=s3_url_delantera,
                s3_url_trasera=s3_url_trasera
            )
            
            print(f"Documento procesado con ID: {doc_id}")
            return doc_id
            
        except Exception as e:
            print(f"Error procesando documento: {str(e)}")
            print(traceback.format_exc())
            return None
    
    def _descargar_y_subir_foto_kobo(self, id_encuestado, asset_url, tipo_foto):
        """
        Descarga una foto de KoboToolbox y la sube a S3
        """
        if not asset_url:
            return None
            
        try:
            print(f"Descargando {tipo_foto} desde KoboToolbox: {asset_url}")
            
            # Obtener la URL real del asset
            download_url = self._get_kobo_download_url(asset_url)
            
            if not download_url:
                print(f"No se pudo obtener URL de descarga para {tipo_foto}")
                return None
                
            # Descargar la imagen
            response = requests.get(
                download_url,
                headers=self.kobo_headers,
                timeout=30,
                stream=True
            )
            response.raise_for_status()
            
            # Subir a S3
            ext = self._determinar_extension(
                response.headers.get('content-type', 'image/jpeg'),
                download_url
            )
            s3_key = f"kobo-images/{id_encuestado}/{id_encuestado}_{tipo_foto}{ext}"
            
            s3_url = self.uploader.subir_foto(
                file_bytes=BytesIO(response.content),
                object_name=s3_key,
                content_type=response.headers.get('content-type', 'image/jpeg')
            )
            
            print(f"Imagen {tipo_foto} subida a S3: {s3_url}")
            return s3_url
            
        except Exception as e:
            print(f"Error procesando {tipo_foto}: {str(e)}")
            print(traceback.format_exc())
            return None
    
    def _get_kobo_download_url(self, asset_url):
        """
        Obtiene la URL directa de descarga del asset en KoboToolbox
        """
        try:
            # Verificar si la URL es válida
            if not asset_url:
                return None
                
            # Si es una URL de API, obtener la URL directa
            if '/api/v2/assets/' in asset_url:
                response = requests.get(
                    asset_url,
                    headers=self.kobo_headers,
                    timeout=10
                )
                response.raise_for_status()
                return response.json().get('file')
            
            # Si ya es una URL directa, usarla tal cual
            return asset_url
            
        except Exception as e:
            print(f"Error obteniendo URL de Kobo: {str(e)}")
            print(traceback.format_exc())
            return None
    
    def _determinar_extension(self, content_type, url):
        """Determina la extensión del archivo"""
        ext_map = {
            'image/jpeg': '.jpg',
            'image/png': '.png',
            'image/gif': '.gif',
            'application/octet-stream': '.jpg'  # Por defecto para binarios
        }
        
        # Por content-type
        ext = ext_map.get(content_type.split(';')[0].lower(), '.jpg')
        
        # Verificar extensión en URL
        if url:
            url_ext = os.path.splitext(urlparse(url).path)[1].lower()
            if url_ext in ext_map.values():
                ext = url_ext
            
        return ext