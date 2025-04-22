from Modelo.base_model import BaseModel
from bson import ObjectId
from datetime import datetime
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

    def guardar_fotos(self, id_encuestado, foto_delantera, foto_trasera):
        """
        Guarda o actualiza las fotos asociadas a un encuestado.
        """
        self.collection.update_one(
            {"_id": ObjectId(id_encuestado)},
            {
                "$set": {
                    "foto_delantera": foto_delantera,
                    "foto_trasera": foto_trasera,
                    "fecha_actualizacion": datetime.utcnow()
                }
            },
            upsert=True
        )
