# app/models/encuestadorModel.py
# lógica relacionada con la interacción con la base de datos MongoDB

from Modelo.base_model import BaseModel
from pymongo import ASCENDING

class EncuestadorModel(BaseModel):
    def __init__(self):
        
        super().__init__("encuestadores", "ENCR")
        
    def _ensure_indexes(self):
        self.collection.create_index(
            [("cedula_encuestador", ASCENDING)],
            unique=True,
            name="idx_cedula_encuestador"
        )
        
    
    def mapeo_encuestador(self, data: dict):
        datos_filtrados_encuestador = {
            "cedula_encuestador": data.get(f"{self.gpdb}/cedula_encuestador"),
            #creo que falta nombre y codigo
        }
        return datos_filtrados_encuestador
    
    def insertar(self, data, session=None):
        data.setdefault("activo", True)
        data.setdefault("conteo_encuestados", 0)
        return super().insertar(data, session=session)

    def incrementar_conteo(self, cedula_encuestador, session=None):
        return self.collection.update_one(
            {"cedula_encuestador": cedula_encuestador},
            {"$inc": {"conteo_encuestados": 1}},
            session=session
        )

    def cambiar_estado(self, cedula_encuestador, activo, session=None):
        return self.collection.update_one(
            {"cedula_encuestador": cedula_encuestador},
            {"$set": {"activo": activo}},
            session=session
        )

    def buscar_por_cedula(self, cedula):
        return self.collection.find_one({"cedula_encuestador": cedula})
    
    def obtener_activos(self):
        return list(self.collection.find({"activo": True}))
