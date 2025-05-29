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
        #ubicacion_raw = data.get(f"{self.gpdb}/ubicacion_predio", "").split()
        datos_filtrados_actividad_cabecera = {
            "almacenamiento_agua_actividad": data.get(f"{self.gpc2}/almacenamiento_agua_actividad")
            #"nombre_predio": data.get(f"{self.gpdb}/nombre_predio"),
            #"ubicacion_predio": {
            #   "latitud": float(ubicacion_raw[0]) if len(ubicacion_raw) > 0 else None,
            #    "longitud": float(ubicacion_raw[1]) if len(ubicacion_raw) > 1 else None,
            #    "altitud": float(ubicacion_raw[2]) if len(ubicacion_raw) > 2 else None,
            #    "precision": float(ubicacion_raw[3]) if len(ubicacion_raw) > 3 else None
            #},
            #"num_predios": data.get(f"{self.gpc2}/num_predios")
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
                    "otro_desarrollo_actividad": predio_raw.get(f"{self.gpcga}group_area_productiva/group_informacion_actividad/otro_desarrollo_actividad"),
                    #"almacenamiento_agua_actividad": predio_raw.get(f"{self.gpc2}/almacenamiento_agua_actividad"),
                    "otro_almacenamiento_agua": actividad.get(f"/otro_almacenamiento_agua"),
                    "acceso_a": actividad.get(f"{actividades_key}/acceso_a"),
                    "vias_acceso": actividad.get(f"{actividades_key}/vias_acceso"),
                    "estado_vias": actividad.get(f"{actividades_key}/estado_vias"),
                    "vias_habilitadas": actividad.get(f"{actividades_key}/vias_habilitadas"),
                    "agua_actividad": actividad.get(f"{actividades_key}/agua_actividad"),
                    "dificultades_uso_agua":actividad.get(f"{actividades_key}/dificultades_uso_agua"),
                    "desecho_aguas": actividad.get(f"{actividades_key}/desecho_aguas"),
                    "energia_actividad": actividad.get(f"{actividades_key}/energia_actividad"),
                    "otra_energia_actividad": actividad.get(f"{actividades_key}/otra_energia_actividad"),
                    "practicas_actividad": actividad.get(f"{actividades_key}/practicas_actividad"),
                    "otra_practica_actividad": actividad.get(f"{actividades_key}/otra_practica_actividad"),
                    "quimicos_actividad": actividad.get(f"{actividades_key}/quimicos_actividad"),
                    "control_plagas": actividad.get(f"{actividades_key}/control_plagas"),
                    "capacitacion_quimicos": actividad.get(f"{actividades_key}/capacitacion_quimicos"),
                    "insumo_actividad": actividad.get(f"{actividades_key}/insumo_actividad"),
                    "capacitacion_insumos": actividad.get(f"{actividades_key}/capacitacion_insumos"),
                    "desecho_contenedores": actividad.get(f"{actividades_key}/desecho_contenedores"),
                    "otro_desecho_contenedores": actividad.get(f"{actividades_key}/otro_desecho_contenedores"),
                    "participacion_actividades": actividad.get(f"{actividades_key}/participacion_actividades"),
                    "otra_participacion_actividades": actividad.get(f"{actividades_key}/otra_participacion_actividades"),
                    "promotores_actividades": actividad.get(f"{actividades_key}/promotores_actividades"),
                    "otro_promotor_actividades": actividad.get(f"{actividades_key}/otro_promotor_actividades"),
                    "acuerdos_comunidad": actividad.get(f"{actividades_key}/acuerdos_comunidad"),
                    "otros_acuerdos_comunidad": actividad.get(f"{actividades_key}/otros_acuerdos_comunidad")
                }
                actividades.append(datos_actividad)
                
        return actividades
