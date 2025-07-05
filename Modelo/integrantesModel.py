# app/models/nucleo_familiarModel.py
# lógica relacionada con la interacción con la base de datos MongoDB

from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Utiles.util import Util

util = Util()

class IntegrantesModel(BaseModel):
    def __init__(self):
        super().__init__("integrantes", "IT")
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
    def mapeo_integrantes(self, data: dict):
        integrantes = []
        if self.gpcgi in data and isinstance(data[self.gpcgi], list):
            for integrante in data[self.gpcgi]:
                recibe_ingreso, cual_ingreso = util.obtener_condicional(integrante, f"{self.gpcgi}/recibe_ingreso", f"{self.gpcgi}/cual_ingreso")  
                tipo_integrante, otro_tipo_integrante = util.obtener_campo_otro(integrante, f"{self.gpcgi}/tipo_integrante", f"{self.gpcgi}/otro_tipo_integrante")
                grupo_etnico, otro_grupo_etnico = util.obtener_campo_otro(integrante, f"{self.gpcgi}/grupo_etnico", f"{self.gpcgi}/otro_grupo_etnico")
                ocupacion_actual, detalle_ocupacion = util.obtener_ocupacion(integrante, f"{self.gpcgi}/ocupacion_actual", self.empleos)
                tiene_discapacidad, tipo_discapacidad = util.agregar_a_lista(integrante, f"{self.gpcgi}/tiene_discapacidad", f"{self.gpcgi}/tipo_discapapacidad")
                
                #aprobado_credito, espacios_participacion = util.agregar_a_lista(data, f"{self.gpc4}/aprobado_credito", f"{self.gpc5}/espacios_participacion") 
                
                integrantes.append({
                    # Esta parte debe pasarse a una colección general o corregir la logica de datos
                    
                    
                    # Mapeo de los campos del capitulo 5
                    
                    # "aprobado_credito": aprobado_credito,
                    
                    #"espacios_participacion": data.get(f"{self.gpc5}/espacios_participacion"),
                    #"espacios_participacion_otro_organizacion": data.get(f"{self.gpc5}/espacios_participacion_otro_organizacion"),
                    #"otro_espacio_participacion": data.get(f"{self.gpc5}/otro_espacio_participacion"),
                    #"organizacion": data.get(f"{self.gpc5}/organizacion"),
                    #"otra_organizacion": data.get(f"{self.gpc5}/otra_organizacion"),

          
                    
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
                
        return integrantes