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
        
    def mapeo_actividad_cabecera(self, data: dict):
        datos_filtrados_actividad_cabecera = {
            "almacenamiento_agua_actividad": data.get(f"{self.gpc2}/almacenamiento_agua_actividad"),
            "otro_almacenamiento_agua": data.get(f"{self.gpc2}/otro_almacenamiento_agua"),
            "acceso_a": data.get(f"{self.gpc2}/acceso_a"),
            "vias_acceso": data.get(f"{self.gpc2}/vias_acceso"),
            "estado_vias": data.get(f"{self.gpc2}/estado_vias"),
            "vias_habilitadas": data.get(f"{self.gpc2}/vias_habilitadas"),
            "agua_actividad": data.get(f"{self.gpc2}/agua_actividad"),
            "dificultades_uso_agua":data.get(f"{self.gpc2}/dificultades_uso_agua"),
            "desecho_aguas": data.get(f"{self.gpc2}/desecho_aguas"),
            "energia_actividad": data.get(f"{self.gpc2}/energia_actividad"),
            "otra_energia_actividad": data.get(f"{self.gpc2}/otra_energia_actividad"),
            "practicas_actividad": data.get(f"{self.gpc2}/practicas_actividad"),
            "otra_practica_actividad": data.get(f"{self.gpc2}/otra_practica_actividad"),
            "quimicos_actividad": data.get(f"{self.gpc2}/quimicos_actividad"),
            "control_plagas": data.get(f"{self.gpc2}/control_plagas"),
            "capacitacion_quimicos": data.get(f"{self.gpc2}/capacitacion_quimicos"),
            "insumo_actividad": data.get(f"{self.gpc2}/insumo_actividad"),
            "capacitacion_insumos": data.get(f"{self.gpc2}/capacitacion_insumos"),
            "desecho_contenedores": data.get(f"{self.gpc2}/desecho_contenedores"),
            "otro_desecho_contenedores": data.get(f"{self.gpc2}/otro_desecho_contenedores"),
            "participacion_actividades": data.get(f"{self.gpc2}/participacion_actividades"),
            "otra_participacion_actividades": data.get(f"{self.gpc2}/otra_participacion_actividades"),
            "promotores_actividades": data.get(f"{self.gpc2}/promotores_actividades"),
            "otro_promotor_actividades": data.get(f"{self.gpc2}/otro_promotor_actividades"),
            "acuerdos_comunidad": data.get(f"{self.gpc2}/acuerdos_comunidad"),
            "otros_acuerdos_comunidad": data.get(f"{self.gpc2}/otros_acuerdos_comunidad")            
            
        }
        return datos_filtrados_actividad_cabecera
    

    def mapeo_actividad(self, predio_raw: dict, actividades_key: str):
        actividades = []
        if actividades_key in predio_raw and isinstance(predio_raw[actividades_key], list):
            for actividad in predio_raw[actividades_key]:
                datos_actividad = {
                    "num_actividades": predio_raw.get(f"{self.gpc2}/group_informacion_predio/group_area_productiva/num_actividades"),
                    "actividad_predio": actividad.get(f"{actividades_key}/actividad_predio"),
                    "otra_iniciativa_productiva_001": actividad.get(f"{actividades_key}/otra_iniciativa_productiva_001"),  
                    "otra_iniciativa_productiva_002": actividad.get(f"{actividades_key}/otra_iniciativa_productiva_002"),
                    "otra_iniciativa_productiva_003": actividad.get(f"{actividades_key}/otra_iniciativa_productiva_003"),
                    "otra_actividad": actividad.get(f"{actividades_key}/otra_actividad"), 
                    "area_actividad": actividad.get(f"{actividades_key}/area_actividad"),
                    "comprador_actividad": actividad.get(f"{actividades_key}/comprador_actividad"),
                    "otro_comprador_actividad":actividad.get(f"{actividades_key}/otro_comprador_actividad"),
                    "etapa_actividad": actividad.get(f"{actividades_key}/etapa_actividad"),
                    "tiempo_actividad": actividad.get(f"{actividades_key}/tiempo_actividad"),
                    "registros_produccion": actividad.get(f"{actividades_key}/registros_produccion"),
                    "ventas_actividad": actividad.get(f"{actividades_key}/ventas_actividad"),
                    "desarrollo_actividad": actividad.get(f"{actividades_key}/desarrollo_actividad"),
                    "otro_municipio": actividad.get(f"/{self.gpcga}group_area_productiva/group_informacion_actividad/otro_municipio"),
                    "otro_desarrollo_actividad": predio_raw.get(f"{self.gpcga}group_area_productiva/group_informacion_actividad/otro_desarrollo_actividad")
                }
                actividades.append(datos_actividad)
                
        return actividades
