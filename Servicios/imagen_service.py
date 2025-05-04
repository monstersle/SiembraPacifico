#servicios/imagen_service.py

from datetime import datetime
import pytz
import os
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
        self.colombia_tz = pytz.timezone('America/Bogota')

    def procesar_documento_encuestado(self, id_encuestado, foto_delantera_url=None, foto_trasera_url=None):
        if not id_encuestado:
            raise ValueError("Se requiere un ID de encuestado válido")
        
        # Validar que al menos una URL esté presente
        if not foto_delantera_url and not foto_trasera_url:
            raise ValueError("Se requiere al menos una URL de imagen")

        try:
            resultados = {
                'delantera': None,
                'trasera': None,
                'documento_id': None
            }

            # Procesar foto delantera si existe
            if foto_delantera_url:
                resultados['delantera'] = self._procesar_imagen(
                    id_encuestado, 
                    foto_delantera_url, 
                    "delantera"
                )

            # Procesar foto trasera si existe
            if foto_trasera_url:
                resultados['trasera'] = self._procesar_imagen(
                    id_encuestado, 
                    foto_trasera_url, 
                    "trasera"
                )

            # Crear registro en la base de datos
            resultados['documento_id'] = self._crear_registro_documento(
                id_encuestado,
                resultados['delantera'],
                resultados['trasera']
            )

            return resultados['documento_id']

        except Exception as e:
            # Limpieza en caso de error (opcional)
            self._limpiar_archivos_fallidos(
                resultados.get('delantera'),
                resultados.get('trasera')
            )
            raise

    def _procesar_imagen(self, id_encuestado, image_url, tipo_foto):
        """Método privado para procesar una sola imagen"""
        try:
            # 1. Obtener URL real de descarga
            download_url = self._get_kobo_download_url(image_url)
            
            # 2. Descargar imagen
            response = requests.get(
                download_url,
                headers=self.kobo_headers,
                timeout=30
            )
            response.raise_for_status()
            
            # 3. Determinar extensión
            ext = self._determinar_extension(
                response.headers.get('content-type'),
                download_url
            )
            
            # 4. Generar nombre único para S3
            timestamp = datetime.now(self.colombia_tz).strftime("%Y%m%d%H%M%S")
            s3_key = f"documentos/{id_encuestado}/{tipo_foto}_{timestamp}{ext}"
            
            # 5. Subir a S3
            s3_url = self.uploader.subir_foto(
                file_bytes=BytesIO(response.content),
                object_name=s3_key,
                content_type=response.headers.get('content-type', 'image/jpeg')
            )
            
            return {
                'url_original': image_url,
                'url_s3': s3_url,
                'tipo': tipo_foto,
                'fecha_procesamiento': datetime.now(self.colombia_tz)
            }

        except Exception as e:
            print(f"Error procesando imagen {tipo_foto}: {str(e)}")
            raise

    def _crear_registro_documento(self, id_encuestado, datos_delantera=None, datos_trasera=None):
        """Crea el registro en la colección foto_documento"""
        doc_data = {
            'persona_id': id_encuestado,
            'fecha_creacion': datetime.now(self.colombia_tz),
            'procesamiento': {
                'delantera': datos_delantera,
                'trasera': datos_trasera
            }
        }

        if datos_delantera:
            doc_data['foto_delantera'] = datos_delantera['url_s3']
        
        if datos_trasera:
            doc_data['foto_trasera'] = datos_trasera['url_s3']

        return str(self.foto_model.insertar(doc_data).inserted_id)

    def _limpiar_archivos_fallidos(self, *archivos):
        """Intenta eliminar archivos subidos parcialmente"""
        for archivo in archivos:
            if archivo and 'url_s3' in archivo:
                try:
                    self.uploader.eliminar_archivo(archivo['url_s3'])
                except Exception as e:
                    print(f"Error limpiando archivo {archivo['url_s3']}: {str(e)}")
    
    def _get_kobo_download_url(self, asset_url):
        """
        Obtiene la URL directa de descarga del asset en KoboToolbox
        """
        try:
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
            raise ValueError("No se pudo obtener la URL de descarga")
    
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
        url_ext = os.path.splitext(urlparse(url).path)[1].lower()
        if url_ext in ext_map.values():
            ext = url_ext
            
        return ext