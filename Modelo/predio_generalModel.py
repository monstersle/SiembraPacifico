#app/modelo/predio_generalModel.py

from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Utiles.util import Util

Util = Util()

class PredioGeneralModel(BaseModel):
    def __init__(self):
        super().__init__("predios_generales", "PRDG")

    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_encuestado", ASCENDING)],
            name="idx_id_predio_general"
        )

    def mapeo_predio_general(self, data: dict):
        ubicacion_raw = data.get(f"{self.gpdb}/ubicacion_predio", "").split()
        datos_filtrados_predio_general = {
            "ubicacion_predio": {
                "latitud": float(ubicacion_raw[0]) if len(ubicacion_raw) > 0 else None,
                "longitud": float(ubicacion_raw[1]) if len(ubicacion_raw) > 1 else None,
                "altitud": float(ubicacion_raw[2]) if len(ubicacion_raw) > 2 else None,
                "precision": float(ubicacion_raw[3]) if len(ubicacion_raw) > 3 else None,
                
                # Mapeo de los campos del capitulo 6
                "cultivos_ilicitos": data.get(f"{self.gpc6}/cultivos_ilicitos"),
                "relacion_cultivos_ilicitos": data.get(f"{self.gpc6}/relacion_cultivos_ilicitos"),
                "cual_cultivo_ilicito": data.get(f"{self.gpc6}/cual_cultivo_ilicito"),
                "cultivo_ilicito_principal": data.get(f"{self.gpc6}/cultivo_ilicito_principal"),
                "area_cultivo_ilicito": data.get(f"{self.gpc6}/area_cultivo_ilicito"),
                "ingresos_cultivos_ilicitos": data.get(f"{self.gpc6}/ingresos_cultivos_ilicitos"),
                "periodo_cultivos": data.get(f"{self.gpc6}/periodo_cultivos"),
                "prertenece_pns": data.get(f"{self.gpc6}/prertenece_pns"),
                "desde_año": data.get(f"{self.gpc6}/desde_año"),
            },
            "num_predios": data.get(f"{self.gpc2}/num_predios")
        }
        
        
        return datos_filtrados_predio_general