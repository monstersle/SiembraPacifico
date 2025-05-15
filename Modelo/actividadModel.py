# app/models/actividadModel.py

from Modelo.base_model import BaseModel
from pymongo import ASCENDING

class ActividadModel(BaseModel):
    def __init__(self):
        super().__init__("actividades", "ACT")

    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_predio", ASCENDING)],
            name="idx_id_predio"
        )

    def mapeo_actividad(self, predio_raw: dict, actividades_key: str):
        actividades = []
        if actividades_key in predio_raw and isinstance(predio_raw[actividades_key], list):
            for actividad in predio_raw[actividades_key]:
                datos_actividad = {
                    "actividad_predio": actividad.get(f"{actividades_key}/actividad_predio"),
                    "area_actividad": actividad.get(f"{actividades_key}/area_actividad"),
                    "comprador_actividad": actividad.get(f"{actividades_key}/comprador_actividad"),
                    "etapa_actividad": actividad.get(f"{actividades_key}/etapa_actividad"),
                    "tiempo_actividad": actividad.get(f"{actividades_key}/tiempo_actividad"),
                    "unidades_actividad": actividad.get(f"{actividades_key}/unidades_actividad"),
                    "registros_produccion": actividad.get(f"{actividades_key}/registros_produccion"),
                    "ventas_actividad": actividad.get(f"{actividades_key}/ventas_actividad"),
                    "desarrollo_actividad": actividad.get(f"{actividades_key}/desarrollo_actividad"),
                    "num_actividades": predio_raw.get(f"{self.gpc2}/group_informacion_predio/group_area_productiva/num_actividades")
                    
                    
                }
                actividades.append(datos_actividad)
                
        return actividades
