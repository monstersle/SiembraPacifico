# Modelo/foto_documento_model.py
from Modelo.base_model import BaseModel
from bson import ObjectId
from datetime import datetime

class FotoDocumentoModel(BaseModel):
    def __init__(self):
        super().__init__("foto_documento", "FD")

    def guardar_fotos(self, id_encuestado, foto_delantera, foto_trasera):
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
