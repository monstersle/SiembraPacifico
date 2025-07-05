from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Modelo.encuestadoModel import EncuestadoModel
from Utiles.util import Util



Encuestado_Model = EncuestadoModel()

util = Util()

class NucleoFamiliarModel(BaseModel):
    def __init__(self):
        super().__init__("nucleos_familiares", "NUC")
        
    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_encuestado", ASCENDING)],
            name="idx_id_encuestado_nucleo"
        )
    def mapeo_NucleoFamiliar(self, data: dict):
        espacios_participacion = util.agregar_a_lista_con_otro(data, f"{self.gpc5}/espacios_participacion", f"{self.gpc5}/otro_espacio_participacion") 
        organizacion = util.agregar_a_lista_con_otro(data, f"{self.gpc5}/organizacion", f"{self.gpc5}/organizacion") 
        servicios_organizacion = util.agregar_a_lista_con_otro(data, f"{self.gpc5}/servicios_organizacion", f"{self.gpc5}/otros_servicios_organizacion") 
        
        datos_filtrados_nucleo_familiar = {
            
        **({"espacios_participacion": espacios_participacion} if espacios_participacion else {}),
        **({"organizacion": organizacion} if organizacion else {}),
        
        **({"servicios_organizacion": servicios_organizacion} if servicios_organizacion else {}),
        
        "organizacion_cooperativa": data.get(f"{self.gpc5}/organizacion_cooperativa"),
        # "servicios_organizacion": data.get(f"{self.gpc5}/servicios_organizacion"),
        "otros_servicios_organizacion": data.get(f"{self.gpc5}/otros_servicios_organizacion"),
        "motivo_no_participacion": data.get(f"{self.gpc5}/motivo_no_participacion"),
                    
                    
        # Mapeo de los campos del capitulo 7
                    
        "lavar": data.get(f"{self.gpc7}/group_tareas_hogar/lavar"),
        "cocinar": data.get(f"{self.gpc7}/group_tareas_hogar/cocinar"),
        "cuidado_ninos": data.get(f"{self.gpc7}/group_tareas_hogar/cuidado_ninos"),
        "cultivar_huerta": data.get(f"{self.gpc7}/group_tareas_hogar/cultivar_huerta"),
        "cosechar_ordenar": data.get(f"{self.gpc7}/group_tareas_hogar/cosechar_ordenar"),
        "mantenimiento_productiva": data.get(f"{self.gpc7}/group_tareas_hogar/mantenimiento_productiva"),
        "mantenimiento_hogar": data.get(f"{self.gpc7}/group_tareas_hogar/mantenimiento_hogar"),
        "trabajo_jornal": data.get(f"{self.gpc7}/group_tareas_hogar/trabajo_jornal"),
        "administrar_ingresos": data.get(f"{self.gpc7}/group_tareas_hogar/administrar_ingresos"),
        "actividades_pagas": data.get(f"{self.gpc7}/actividades_pagas"),
        "cuanto_pago": data.get(f"{self.gpc7}/cuanto_pago"),
        "actividades_religiosas": data.get(f"{self.gpc7}/group_actividades_hogar/actividades_religiosas"),
        "preparacion_festividades": data.get(f"{self.gpc7}/group_actividades_hogar/preparacion_festividades"),
        "reuniones_jac": data.get(f"{self.gpc7}/group_actividades_hogar/reuniones_jac"),
        "reuniones_organizaciones": data.get(f"{self.gpc7}/group_actividades_hogar/reuniones_organizaciones"),
        "trabajo_comunitario": data.get(f"{self.gpc7}/group_actividades_hogar/trabajo_comunitario"),
        "actividades_ingresos_mujeres": data.get(f"{self.gpc7}/actividades_ingresos_mujeres"),
        "otras_actividades": data.get(f"{self.gpc7}/otras_actividades"),
        "concepto_equidad": data.get(f"{self.gpc7}/concepto_equidad"),
        "tipos_violencia": data.get(f"{self.gpc7}/tipos_violencia"),
        "violencia_basada_genero": data.get(f"{self.gpc7}/violencia_basada_genero"),
        "programas_proteccion_mujeres": data.get(f"{self.gpc7}/programas_proteccion_mujeres"),
        "escenarios_participacion_mujer": data.get(f"{self.gpc7}/escenarios_participacion_mujer"),
        "programas_formacion_derechos": data.get(f"{self.gpc7}/programas_formacion_derechos"),
        "capacidad_mujeres": data.get(f"{self.gpc7}/capacidad_mujeres"),
        "identidad_genero": data.get(f"{self.gpc7}/identidad_genero"),
        "otra_identidad_genero": data.get(f"{self.gpc7}/otra_identidad_genero"),
                    
                    
        # Mapeo de los campos del capitulo 8
                    
        "insuficientes_alimentos": data.get(f"{self.gpc8}/insuficientes_alimentos"),
        "sin_alimentacion_nutritiva": data.get(f"{self.gpc8}/sin_alimentacion_nutritiva"),
        "poca_variedad_alimentos": data.get(f"{self.gpc8}/poca_variedad_alimentos"),
        "sin_dac": data.get(f"{self.gpc8}/sin_dac"),
        "comio_menos": data.get(f"{self.gpc8}/comio_menos"),
        "sin_alimentos": data.get(f"{self.gpc8}/sin_alimentos"),
        "tuvo_hambre": data.get(f"{self.gpc8}/tuvo_hambre"),
        "sin_comer": data.get(f"{self.gpc8}/sin_comer"),                
        
        }
        return datos_filtrados_nucleo_familiar