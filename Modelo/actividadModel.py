# app/models/actividadModel.py

from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Utiles.util import Util

util = Util()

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
                comprador_actividad = util.agregar_a_lista_con_otro                             (actividad, f"{actividades_key}/comprador_actividad", 
                                                                                                            f"{actividades_key}/otro_comprador_actividad")

                actividad_predio, otra_iniciativa_productiva_001, otra_iniciativa_productiva_002, otra_iniciativa_productiva_003, otra_actividad = util.agregar_si_es_otr(actividad,    f"{actividades_key}/actividad_predio",
                                                                                                                                                                                        f"{actividades_key}/otra_iniciativa_productiva_001",
                                                                                                                                                                                        f"{actividades_key}/otra_iniciativa_productiva_002",
                                                                                                                                                                                        f"{actividades_key}/otra_iniciativa_productiva_003",
                                                                                                                                                                                        f"{actividades_key}/otra_actividad")
                desarrollo_actividad, otro_municipio, otros_desarrollo_actividad, _, _ = util.agregar_si_es_otr     (actividad, f"{actividades_key}/desarrollo_actividad", 
                                                                                                                                f"{actividades_key}/otro_municipio",
                                                                                                                                f"{actividades_key}/otro_desarrollo_actividad")
                datos_actividad = {
                    "num_actividades": predio_raw.get(f"{self.gpc2}/group_informacion_predio/group_area_productiva/num_actividades"),
                    "actividad_predio": actividad_predio,
                    **({"otra_iniciativa_productiva_001": otra_iniciativa_productiva_001} if otra_iniciativa_productiva_001 else {}),  
                    **({"otra_iniciativa_productiva_002": otra_iniciativa_productiva_002} if otra_iniciativa_productiva_002 else {}),
                    **({"otra_iniciativa_productiva_003": otra_iniciativa_productiva_003} if otra_iniciativa_productiva_003 else {}),
                    **({"otra_actividad": otra_actividad} if otra_actividad else {}), 
                    "area_actividad": actividad.get(f"{actividades_key}/area_actividad"),
                    "comprador_actividad": comprador_actividad,
                    #**({"otro_comprador_actividad": otro_comprador_actividad} if otro_comprador_actividad else {}),
                    "etapa_actividad": actividad.get(f"{actividades_key}/etapa_actividad"),
                    "tiempo_actividad": actividad.get(f"{actividades_key}/tiempo_actividad"),
                    "registros_produccion": actividad.get(f"{actividades_key}/registros_produccion"),
                    "ventas_actividad": actividad.get(f"{actividades_key}/ventas_actividad"),
                    "desarrollo_actividad": desarrollo_actividad,
                    **({"otro_municipio": otro_municipio} if otro_municipio else {}),
                    **({"otro_desarrollo_actividad": otros_desarrollo_actividad} if otros_desarrollo_actividad else {}) 
                }
                actividades.append(datos_actividad)
                
        return actividades
