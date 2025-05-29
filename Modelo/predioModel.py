# app/models/predioModel.py

from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Modelo.actividadModel import ActividadModel

actividad_model = ActividadModel()

class PredioModel(BaseModel):
    def __init__(self):
        super().__init__("predios", "PRD")

    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_encuestado", ASCENDING)],
            name="idx_id_encuestado_predio"
        )
    
    def mapeo_predio(self, data: dict):
        ubicacion_raw = data.get(f"{self.gpdb}/ubicacion_predio", "").split()
        datos_filtrados_predio = {
            #"nombre_predio": data.get(f"{self.gpdb}/nombre_predio"),
            "ubicacion_predio": {
                "latitud": float(ubicacion_raw[0]) if len(ubicacion_raw) > 0 else None,
                "longitud": float(ubicacion_raw[1]) if len(ubicacion_raw) > 1 else None,
                "altitud": float(ubicacion_raw[2]) if len(ubicacion_raw) > 2 else None,
                "precision": float(ubicacion_raw[3]) if len(ubicacion_raw) > 3 else None
            },
            "num_predios": data.get(f"{self.gpc2}/num_predios")
        }
        return datos_filtrados_predio
    
    def mapeo_nucleo_predios(self, data: dict):
        
        nucleo_predios = []
        if f"{self.gpc2}/group_informacion_predio" in data and isinstance(data[f"{self.gpc2}/group_informacion_predio"], list):
            for predio_raw in data[f"{self.gpc2}/group_informacion_predio"]:
                actividades_productivas = []  # Crear lista de actividades para cada predio
                datos_predio = {
                    "nombre_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/nombre_predio"), #se debe verificar... aqui creo debe ir una iteracion por cantidad de predios
                    "cercano_a": predio_raw.get(f"{self.gpc2}/group_informacion_predio/cercano_a"),
                    "minas_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/minas_predio"),
                    "tenencia_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/tenencia_predio"),
                    "otra_relacion_tenencia": predio_raw.get(f"{self.gpc2}/group_informacion_predio/otra_relacion_tenencia"),
                    "documento_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/documento_predio"),
                    "otro_documento_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/otro_documento_predio"),
                    "vive_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/vive_predio"),
                    "frecuencia_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/frecuencia_predio"),
                    "dias_frecuencia": predio_raw.get(f"{self.gpc2}/group_informacion_predio/dias_frecuencia"),
                    "unidad_medida_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/group_area_predio/unidad_medida_predio"),
                    "area_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/group_area_predio/area_predio"),
                    "uso_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/uso_predio"),
                    "porcentaje_conservacion": predio_raw.get(f"{self.gpc2}/group_informacion_predio/group_porcentaje_uso/porcentaje_conservacion"),
                    "porcentaje_productivo": predio_raw.get(f"{self.gpc2}/group_informacion_predio/group_porcentaje_uso/porcentaje_productivo"),
                    "relieve_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/relieve_predio"),
                    "predio_afectado_por": predio_raw.get(f"{self.gpc2}/group_informacion_predio/predio_afectado_por"),
                    "otra_afectacion": predio_raw.get(f"{self.gpc2}/group_informacion_predio/otra_afectacion"),
                    "bosques_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/bosques_predio"),
                    "recursos_bosques": predio_raw.get(f"{self.gpc2}/group_informacion_predio/recursos_bosques"),
                    "madera_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/madera_predio"),
                    "especies_madera": predio_raw.get(f"{self.gpc2}/group_informacion_predio/indique_especies_madera"),
                    "fauna_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/fauna_predio"),
                    "especies_fauna": predio_raw.get(f"{self.gpc2}/group_informacion_predio/indique_especies_fauna"),
                    "otra_especie_fauna": predio_raw.get(f"{self.gpc2}/group_informacion_predio/otra_especie_fauna"),                   
                    "agua_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/agua_predio"),
                    "calidad_agua": predio_raw.get(f"{self.gpc2}/group_informacion_predio/calidad_agua"),
                    "infraestructura_productiva": predio_raw.get(f"{self.gpc2}/group_informacion_predio/infraestructura_productiva"),
                    "otra_infraestructura": predio_raw.get(f"{self.gpc2}/group_informacion_predio/otra_infraestructura"),
                    "mejorado_infraestructura": predio_raw.get(f"{self.gpc2}/group_informacion_predio/mejorado_infraestructura"),
                    "num_actividades": predio_raw.get(f"{self.gpc2}/group_informacion_predio/group_area_productiva/num_actividades"),
                    "actividades": []  # Campo para almacenar las actividades asociadas a este predio
                }
                actividades = actividad_model.mapeo_actividad(
                predio_raw, f"{self.gpc2}/group_informacion_predio/group_area_productiva/group_informacion_actividad")
                datos_predio["actividades"] = actividades
                
                nucleo_predios.append(datos_predio)
                actividades_productivas.append(actividades)# Asignar la lista de actividades al predio actual
        return nucleo_predios, actividades_productivas