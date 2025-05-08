# app/models/predioModel.py
# lógica relacionada con la interacción con la base de datos MongoDB

from Modelo.base_model import BaseModel
from pymongo import ASCENDING

class PredioModel(BaseModel):
    def __init__(self):
        super().__init__("predios", "PRD")

    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_encuestado", ASCENDING)],
            name="idx_id_encuestado_predio"
        )