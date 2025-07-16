# app/models/predioModel.py

from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Modelo.actividadModel import ActividadModel
from Utiles.util import Util

actividad_model = ActividadModel()
util = Util()

class PredioModel(BaseModel):
    def __init__(self):
        super().__init__("predios", "PRD")

    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_encuestado", ASCENDING)],
            name="idx_id_encuestado_predio"
        )
    
    """def mapeo_predio(self, data: dict):
        ubicacion_raw = data.get(f"{self.gpdb}/ubicacion_predio", "").split()
        datos_filtrados_predio = {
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
        
        
        return datos_filtrados_predio"""
    
    def mapeo_nucleo_predios(self, data: dict):
        
        nucleo_predios = []
        if f"{self.gpc2}/group_informacion_predio" in data and isinstance(data[f"{self.gpc2}/group_informacion_predio"], list):
            for predio_raw in data[f"{self.gpc2}/group_informacion_predio"]:
                tenencia, otra_tenencia = util.obtener_campo_otro                                                (predio_raw,   f"{self.gpc2}/group_informacion_predio/tenencia_predio", f"{self.gpc2}/group_informacion_predio/otra_relacion_tenencia")
                documento_predio, otro_documento_predio  = util.obtener_campo_otro                               (predio_raw,   f"{self.gpc2}/group_informacion_predio/documento_predio", f"{self.gpc2}/group_informacion_predio/otro_documento_predio")
                vive_predio, frecuencia_predio, dias_frecuencia = util.obtener_frec_predio                       (predio_raw,   f"{self.gpc2}/group_informacion_predio/vive_predio", f"{self.gpc2}/group_informacion_predio/frecuencia_predio",  f"{self.gpc2}/group_informacion_predio/dias_frecuencia")
                afectado_por = util.agregar_a_lista_con_otro                                                     (predio_raw,   f"{self.gpc2}/group_informacion_predio/predio_afectado_por", 
                                                                                                                                f"{self.gpc2}/group_informacion_predio/otra_afectacion")
                bosques_predio, _, _ = util.agregar_a_lista_resp_multiple_b                                      (predio_raw,   f"{self.gpc2}/group_informacion_predio/bosques_predio")
                uso_predio, porcentaje_conservacion, porcentaje_productivo = util.agregar_a_lista_resp_multiple_b(predio_raw,   f"{self.gpc2}/group_informacion_predio/uso_predio",
                                                                                                                                f"{self.gpc2}/group_informacion_predio/group_porcentaje_uso/porcentaje_conservacion",
                                                                                                                                f"{self.gpc2}/group_informacion_predio/group_porcentaje_uso/porcentaje_productivo")
                recursos_bosques = util.agregar_a_lista_mul                                                      (predio_raw,   f"{self.gpc2}/group_informacion_predio/recursos_bosques")
                madera_predio, especies_madera = util.agregar_a_lista                                            (predio_raw,   f"{self.gpc2}/group_informacion_predio/madera_predio", f"{self.gpc2}/group_informacion_predio/indique_especies_madera")
                fauna_predio, especies_fauna = util.agg_a_lista_anida_otro                                       (predio_raw,   f"{self.gpc2}/group_informacion_predio/fauna_predio", 
                                                                                                                                f"{self.gpc2}/group_informacion_predio/indique_especies_fauna", 
                                                                                                                                f"{self.gpc2}/group_informacion_predio/otra_especie_fauna")
                agua_predio, calidad_agua, _ = util.agregar_a_lista_resp_multiple_b                              (predio_raw,   f"{self.gpc2}/group_informacion_predio/agua_predio", 
                                                                                                                                f"{self.gpc2}/group_informacion_predio/calidad_agua")
                infraestructura_productiva = util.agregar_a_lista_con_otro                                       (predio_raw,   f"{self.gpc2}/group_informacion_predio/infraestructura_productiva", 
                                                                                                                                f"{self.gpc2}/group_informacion_predio/otra_infraestructura")
                
                
                actividades_productivas = []  # Crear lista de actividades para cada predio
                datos_predio = {
                    "nombre_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/nombre_predio"),
                    "cercano_a": predio_raw.get(f"{self.gpc2}/group_informacion_predio/cercano_a"),
                    "minas_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/minas_predio"),
                    "tenencia_predio": tenencia,
                    **({"otra_relacion_tenencia ": otra_tenencia} if otra_tenencia else {}),
                    "documento_predio": documento_predio,
                    **({"otro_documento_predio": otro_documento_predio} if otro_documento_predio else {}),
                    "vive_predio": vive_predio,
                    **({"frecuencia_predio": frecuencia_predio} if frecuencia_predio else{}),
                    **({"dias_frecuencia": dias_frecuencia} if dias_frecuencia else{}),
                    "unidad_medida_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/group_area_predio/unidad_medida_predio"),
                    "area_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/group_area_predio/area_predio"),
                    "uso_predio": uso_predio,
                    **({"porcentaje_conservacion": porcentaje_conservacion} if porcentaje_conservacion else{}),
                    **({"porcentaje_productivo": porcentaje_productivo} if porcentaje_productivo else{}),
                    "relieve_predio": predio_raw.get(f"{self.gpc2}/group_informacion_predio/relieve_predio"),
                    **({"predio_afectado_por": afectado_por} if afectado_por else {}),
                    "bosques_predio": bosques_predio,
                    "recursos_bosques": recursos_bosques,
                    "madera_predio": madera_predio,
                    **({"especies_madera": especies_madera} if especies_madera else {}),
                    "fauna_predio": fauna_predio,
                    **({"especies_fauna": especies_fauna} if especies_fauna else {}),
                    "agua_predio": agua_predio,
                    **({"calidad_agua": calidad_agua} if calidad_agua else {}),
                    "num_actividades": predio_raw.get(f"{self.gpc2}/group_informacion_predio/group_area_productiva/num_actividades"),
                    **({"infraestructura_productiva": infraestructura_productiva} if infraestructura_productiva else {}),
                    "actividades": []  # Campo para almacenar las actividades asociadas a este predio
                }
                actividades = actividad_model.mapeo_actividad(
                predio_raw, f"{self.gpc2}/group_informacion_predio/group_area_productiva/group_informacion_actividad")
                datos_predio["actividades"] = actividades
                
                nucleo_predios.append(datos_predio)
                actividades_productivas.append(actividades)# Asignar la lista de actividades al predio actual
        return nucleo_predios, actividades_productivas