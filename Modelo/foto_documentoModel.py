#foto_documentoModel.py

from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Utiles.util import Util

class FotoDocumentoModel(BaseModel):
    def __init__(self):
        super().__init__("fotos_documentos", "FD")
        self._ensure_indexes()

    def _ensure_indexes(self):
        self.collection.create_index(
            [("_id", ASCENDING)],
            name="idx_id_encuestado"
        )

    def mapeo_foto_documento(self, data: dict):
        foto_delantera_filename = data.get(f"{self.gpc1}/group_foto_documento/foto_delantera")
        foto_trasera_filename = data.get(f"{self.gpc1}/group_foto_documento/foto_trasera")
        foto_delantera_url = Util.get_attachment_url(foto_delantera_filename, data)
        foto_trasera_url = Util.get_attachment_url(foto_trasera_filename, data)
        datos_filtrados_foto_documento = {
            "id_encuestado": data.get(f"{self.gpc1}/numero_documento"),
            "foto_delantera": foto_delantera_url,
            "foto_trasera": foto_trasera_url
        }
        return datos_filtrados_foto_documento
    
    def crear_foto_documento(self, id_encuestado:str, s3_url_delantera:str, s3_url_trasera:str):
        """
        Crea un nuevo registro de fotos de documento
        """
        foto_data = {
            "persona_id": id_encuestado,
            "foto_delantera": s3_url_delantera,
            "foto_trasera": s3_url_trasera,
        }
        result = self.insertar(foto_data)
        return str(result.inserted_id)
