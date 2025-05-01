from Modelo.base_model import BaseModel
from bson import ObjectId
from datetime import datetime, timezone, timedelta
from pymongo import ASCENDING

class FotoDocumentoModel(BaseModel):
    def __init__(self):
        super().__init__("foto_documento", "FD")
        self._ensure_indexes()

    def _ensure_indexes(self):
        self.collection.create_index(
            [("_id", ASCENDING)],
            name="idx_id_encuestado"
        )

    def crear_foto_documento(self, id_encuestado, s3_url_delantera, s3_url_trasera):
        """
        Crea un nuevo documento de fotos y retorna su ID.
        """
        foto_data = {
            "persona_id": ObjectId(id_encuestado),
            "foto_delantera": s3_url_delantera,
            "foto_trasera": s3_url_trasera,
            "fecha_creacion": datetime.now(timedelta(hours=-5)),
            "fecha_actualizacion": datetime.now(timedelta(hours=-5))
        }
        result = self.collection.insert_one(foto_data)
        return str(result.inserted_id)
