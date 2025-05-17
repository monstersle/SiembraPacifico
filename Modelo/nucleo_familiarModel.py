# app/models/nucleo_familiarModel.py
# lógica relacionada con la interacción con la base de datos MongoDB

from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Utiles.util import Util

class NucleoFamiliarModel(BaseModel):
    def __init__(self):
        super().__init__("nucleos_familiares", "NUC")

    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_encuestado", ASCENDING)],
            name="idx_id_encuestado_nucleo"
        )
    def mapeo_nucleo_familiar(self, data: dict):
        nucleo_familiar = []
        if self.gpcgi in data and isinstance(data[self.gpcgi], list):
            for integrante in data[self.gpcgi]:
                grupo_etnico = Util.obtener_gp_etnico(integrante, self.gpcgi)
                nucleo_familiar.append({
                    "tipo_integrante": integrante.get(f"{self.gpcgi}/tipo_integrante"),
                    "otro_tipo_integrante": integrante.get(f"{self.gpcgi}/otro_tipo_integrante"), # aqui tambien va una validacion por ende se que se puede reutilizar esa logica en varias partes
                    "sexo_integrante": integrante.get(f"{self.gpcgi}/sexo_integrante"),
                    "edad_integrante": integrante.get(f"{self.gpcgi}/edad_integrante"),
                    "leer_escribir": integrante.get(f"{self.gpcgi}/leer_escribir"),
                    "nivel_escolaridad": integrante.get(f"{self.gpcgi}/nivel_escolaridad"),
                    "estudia_actualmente": integrante.get(f"{self.gpcgi}/estudia_actualmente"),
                    "recibe_ingreso": integrante.get(f"{self.gpcgi}/recibe_ingreso"),
                    "cual_ingreso": integrante.get(f"{self.gpcgi}/cual_ingreso"),
                    "embarazo_lactando": integrante.get(f"{self.gpcgi}/embarazo_lactando"),
                    "tiene_discapacidad": integrante.get(f"{self.gpcgi}/tiene_discapacidad"),
                    "tipo_discapacidad": integrante.get(f"{self.gpcgi}/tipo_discapapacidad"),
                    "grupo_etnico": grupo_etnico,
                    "otro_grupo_etnico": integrante.get(f"{self.gpcgi}/otro_grupo_etnico"),
                    "empleado_en": integrante.get(f"{self.gpcgi}/empleado_en"),
                    "independiente_en": integrante.get(f"{self.gpcgi}/independiente_en"),
                    "otra_ocupacion": integrante.get(f"{self.gpcgi}/otra_ocupacion"),
                    "regimen_salud": integrante.get(f"{self.gpcgi}/regimen_salud"),
                    "grupo_atencion_especial": integrante.get(f"{self.gpcgi}/grupo_atencion_especial"),
                    "ocupacion_actual": integrante.get(f"{self.gpcgi}/ocupacion_actual")
                    
                })
                
        return nucleo_familiar