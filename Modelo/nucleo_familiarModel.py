# app/models/nucleo_familiarModel.py
# lógica relacionada con la interacción con la base de datos MongoDB

from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Utiles.util import Util

util = Util()

class NucleoFamiliarModel(BaseModel):
    def __init__(self):
        super().__init__("nucleos_familiares", "NUC")
        self.empleos = {
            'otro': f"{self.gpcgi}/otra_ocupacion",
            'empleado': f"{self.gpcgi}/empleado_en",
            'independiente': f"{self.gpcgi}/independiente_en"
        }
        
        self.etnia = f"{self.gpcgi}/grupo_etnico"

    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_encuestado", ASCENDING)],
            name="idx_id_encuestado_nucleo"
        )
    def mapeo_nucleo_familiar(self, data: dict):
        nucleo_familiar = []
        if self.gpcgi in data and isinstance(data[self.gpcgi], list):
            for integrante in data[self.gpcgi]:
                recibe_ingreso, cual_ingreso = util.obtener_condicional(integrante, f"{self.gpcgi}/recibe_ingreso", f"{self.gpcgi}/cual_ingreso")  
                tipo_integrante, otro_tipo_integrante = util.obtener_campo_otro(integrante, f"{self.gpcgi}/tipo_integrante", f"{self.gpcgi}/otro_tipo_integrante")
                grupo_etnico, otro_grupo_etnico = util.obtener_campo_otro(integrante, f"{self.gpcgi}/grupo_etnico", f"{self.gpcgi}/otro_grupo_etnico")
                ocupacion_actual, detalle_ocupacion = Util.obtener_ocupacion(integrante, f"{self.gpcgi}/ocupacion_actual", self.empleos)
                tiene_discapacidad, tipo_discapacidad = util.agregar_a_lista(integrante, f"{self.gpcgi}/tiene_discapacidad", f"{self.gpcgi}/tipo_discapapacidad")
                
                nucleo_familiar.append({
                    # Esta parte debe pasarse a una colección general o corregir la logica de datos
                    
                    
                    # Mapeo de los campos del capitulo 5
                    
                    "espacios_participacion": data.get(f"{self.gpc5}/espacios_participacion"),
                    "espacios_participacion_otro_organizacion": data.get(f"{self.gpc5}/espacios_participacion_otro_organizacion"),
                    "otro_espacio_participacion": data.get(f"{self.gpc5}/otro_espacio_participacion"),
                    "organizacion": data.get(f"{self.gpc5}/organizacion"),
                    "otra_organizacion": data.get(f"{self.gpc5}/otra_organizacion"),
                    "organizacion_cooperativa": data.get(f"{self.gpc5}/organizacion_cooperativa"),
                    "servicios_organizacion": data.get(f"{self.gpc5}/servicios_organizacion"),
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
          
                    
                    "tipo_integrante": tipo_integrante,
                    **({"otro_tipo_integrante": otro_tipo_integrante} if otro_tipo_integrante else {}),
                    "sexo_integrante": integrante.get(f"{self.gpcgi}/sexo_integrante"),
                    "edad_integrante": integrante.get(f"{self.gpcgi}/edad_integrante"),
                    "leer_escribir": integrante.get(f"{self.gpcgi}/leer_escribir"),
                    "nivel_escolaridad": integrante.get(f"{self.gpcgi}/nivel_escolaridad"),
                    "estudia_actualmente": integrante.get(f"{self.gpcgi}/estudia_actualmente"),
                    "recibe_ingreso": recibe_ingreso,
                    **({"cual_ingreso": cual_ingreso} if cual_ingreso else {}),
                    "embarazo_lactando": integrante.get(f"{self.gpcgi}/embarazo_lactando"),
                    "tiene_discapacidad": tiene_discapacidad, #integrante.get(f"{self.gpcgi}/tiene_discapacidad"),
                    **({"tipo_discapacidad": tipo_discapacidad} if tipo_discapacidad else {}), #integrante.get(f"{self.gpcgi}/tipo_discapapacidad"),
                    "grupo_etnico": grupo_etnico,
                    **({"otro_grupo_etnico": otro_grupo_etnico} if otro_grupo_etnico else {}),
                    "ocupacion_actual": ocupacion_actual,#integrante.get(f"{self.gpcgi}/ocupacion_actual")
                    **({"detalle_ocupacion": detalle_ocupacion} if detalle_ocupacion else {})
                })
                
        return nucleo_familiar