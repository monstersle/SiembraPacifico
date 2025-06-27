#app/modelo/actividad_generalModel.py

from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Utiles.util import Util

util = Util()

class ActividadGeneralModel(BaseModel):
    def __init__(self):
        super().__init__("actividades_generales", "ACTG")

    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_encuestado", ASCENDING)],
            name="idx_id_actividad_general"
        )

    def mapeo_actividad_general(self, data: dict):
        almacenamiento_agua_actividad = util.agregar_a_lista_con_otro               (data,  f"{self.gpc2}/almacenamiento_agua_actividad", 
                                                                                            f"{self.gpc2}/otro_almacenamiento_agua")
        energia_actividad, detalle_otra_energia_actividad = util.obtener_campo_otro (data,  f"{self.gpc2}/energia_actividad", 
                                                                                            f"{self.gpc2}/otra_energia_actividad")
        acuerdo_comunidad, otros_acuerdos_comunidad = util.obtener_campo_otro       (data,  f"{self.gpc2}/acuerdos_comunidad", 
                                                                                            f"{self.gpc2}/otros_acuerdos_comunidad")
        practicas_actividad = util.agregar_a_lista_con_otro      (data,  f"{self.gpc2}/practicas_actividad", 
                                                                                            f"{self.gpc2}/otra_practica_actividad")
        
        control_plagas = util.agregar_a_lista_mul                (data, f"{self.gpc2}/control_plagas")
        desecho_aguas = util.agregar_a_lista_mul                 (data, f"{self.gpc2}/desecho_aguas")
        dificultades_uso_agua = util.agregar_a_lista_mul         (data, f"{self.gpc2}/dificultades_uso_agua")
        
        desecho_contenedores, otro_desecho_contenedores  = util.obtener_campo_otro           (data, f"{self.gpc2}/desecho_contenedores",
                                                                        f"{self.gpc2}/otro_desecho_contenedores")
        participacion_actividades = util.agregar_a_lista_con_otro(data, f"{self.gpc2}/participacion_actividades",
                                                                        f"{self.gpc2}/otra_participacion_actividades")
        promotores_actividades = util.agregar_a_lista_con_otro(data,    f"{self.gpc2}/promotores_actividades",
                                                                        f"{self.gpc2}/otro_promotor_actividades")
        
        datos_filtrados_actividad_general = {

            **({"almacenamiento_agua_actividad": almacenamiento_agua_actividad} if almacenamiento_agua_actividad else {}),
            "acceso_a": data.get(f"{self.gpc2}/acceso_a"),
            "vias_acceso": data.get(f"{self.gpc2}/vias_acceso"),
            "estado_vias": data.get(f"{self.gpc2}/estado_vias"),
            "vias_habilitadas": data.get(f"{self.gpc2}/vias_habilitadas"),
            "agua_actividad": data.get(f"{self.gpc2}/agua_actividad"),
            "dificultades_uso_agua":dificultades_uso_agua,
            "desecho_aguas": desecho_aguas,
            "energia_actividad": energia_actividad,
            **({"otra_energia_actividad": detalle_otra_energia_actividad} if detalle_otra_energia_actividad else {}),
            "practicas_actividad": practicas_actividad,
            "quimicos_actividad": data.get(f"{self.gpc2}/quimicos_actividad"),
            "control_plagas": control_plagas,
            "capacitacion_quimicos": data.get(f"{self.gpc2}/capacitacion_quimicos"),
            "insumo_actividad": data.get(f"{self.gpc2}/insumo_actividad"),
            "capacitacion_insumos": data.get(f"{self.gpc2}/capacitacion_insumos"),
            "desecho_contenedores": desecho_contenedores,
            **({"otro_desecho_contenedores": otro_desecho_contenedores} if otro_desecho_contenedores else {}),
            "participacion_actividades": participacion_actividades,
            #"otra_participacion_actividades": data.get(f"{self.gpc2}/otra_participacion_actividades"),
            "promotores_actividades": promotores_actividades,
            #"otro_promotor_actividades": data.get(f"{self.gpc2}/otro_promotor_actividades"),
            "acuerdos_comunidad": acuerdo_comunidad,
            **({"otros_acuerdos_comunidad": otros_acuerdos_comunidad} if otros_acuerdos_comunidad else {})
        }
        return datos_filtrados_actividad_general
    