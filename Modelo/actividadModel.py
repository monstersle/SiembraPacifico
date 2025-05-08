# app/models/actividadModel.py

from Modelo.base_model import BaseModel
from pymongo import ASCENDING

class actividadModel(BaseModel):
    def __init__(self):
        super().__init__("actividades", "ACT")

    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_predio", ASCENDING)],
            name="idx_id_predio"
        )