# app/models/encuestadoModel.py
# lógica relacionada con la interacción con la base de datos MongoDB

from Modelo.base_model import BaseModel
from pymongo import ASCENDING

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
            [("cedula_encuestador", ASCENDING)],
            name="idx_cedula_encuestador"
        )

    def buscar_por_numero_documento(self, numero_documento):
        return self.collection.find_one({"numero_documento": numero_documento})
    
    def buscar_por_encuestador(self, id_encuestador):
        return list(self.collection.find({"cedula_encuestador": id_encuestador}))