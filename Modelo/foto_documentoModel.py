#foto_documentoModel.py

from Modelo.base_model import BaseModel
from pymongo import ASCENDING

class FotoDocumentoModel(BaseModel):
    def __init__(self):
        super().__init__("fotos_documentos", "FD")
        self._ensure_indexes()

    def _ensure_indexes(self):
        self.collection.create_index(
            [("_id", ASCENDING)],
            name="idx_id_encuestado"
        )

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
