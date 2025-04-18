from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from datetime import datetime

class EncuestadoModel(BaseModel):
    def __init__(self):
        super().__init__("encuestados", "ENC")
        
    def _ensure_indexes(self):
        self.collection.create_index(
            [("numero_documento", ASCENDING)],
            unique=True,
            name="idx_numero_documento"
        )
        self.collection.create_index(
            [("id_encuestador", ASCENDING)],
            name="idx_id_encuestador"
        )
        self.collection.create_index(
            [("fecha_creacion", ASCENDING)],
            name="idx_fecha_creacion"
        )

    def buscar_por_numero_documento(self, numero_documento):
        return self.collection.find_one({"numero_documento": numero_documento})
    
    def buscar_por_encuestador(self, id_encuestador):
        return list(self.collection.find({"id_encuestador": id_encuestador}))
    
    def actualizar_imagen(self, encuestado_id, file_id):
        return self.actualizar_por_id(
            encuestado_id,
            {"imagen_id": file_id}
        )