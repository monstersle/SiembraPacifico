# app/models/predioModel.py

from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Modelo.encuestadoModel import EncuestadoModel

Encuestado_Model = EncuestadoModel()

class viviendaModel(BaseModel):
    def __init__(self):
        super().__init__("Vivienda", "VVD")

    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_encuestado", ASCENDING)],
            name="idx_id_encuestado_predio"
        )
    
    def mapeo_vivienda(self, data: dict):

        datos_filtrados_vivienda = {
        "energia_electrica_vivienda": data.get(f"{self.gpc3}/energia_electrica_vivienda"),
        "material_vivienda_piso": data.get(f"{self.gpc3}/veredagroup_material_vivienda/material_vivienda_piso"),
        "material_vivienda_paredes": data.get(f"{self.gpc3}/group_material_vivienda/material_vivienda_paredes"),
        "material_vivienda_techo": data.get(f"{self.gpc3}/group_material_vivienda/material_vivienda_techo"),
        "agua_vivienda": data.get(f"{self.gpc3}/agua_vivienda"),
        "Sistemas_desechos_vivienda": data.get(f"{self.gpc3}/sistemas_desechos_vivienda"),
        "otros_sistemas_desechos": data.get(f"{self.gpc3}/otros_sistemas_desechos"),
        "agua_residuales_vivienda": data.get(f"{self.gpc3}/aguas_residuales_vivienda"),
        "energia_cocina_vivienda": data.get(f"{self.gpc3}/energia_cocina_vivienda"),
        "eliminar_basura": data.get(f"{self.gpc3}/eliminar_basura"),
        "num_personas_habitacion": data.get(f"{self.gpc3}/num_personas_habitacion"),-
        "ninos_acceso_a": data.get(f"{self.gpc3}/ninos_acceso_a"),
        "acceso_salud": data.get(f"{self.gpc3}/acceso_salud"),
        "otro_acceso_salud": data.get(f"{self.gpc3}/otro_acceso_salud"),
        "via_vereda": data.get(f"{self.gpc3}/via_vereda"),
        "unidad_distancia": data.get(f"{self.gpc3}/group_informacion_desplazamien/unidad_distancia"),
        "distancia_cabecera": data.get(f"{self.gpc3}/group_informacion_desplazamien/distancia_cabecera"),
        "distancia_puesto_salud": data.get(f"{self.gpc3}/group_informacion_desplazamien/distancia_puesto_salud"),
        "distancia_escuela": data.get(f"{self.gpc3}/group_informacion_desplazamien/distancia_escuela"),
        "medio_transporte": data.get(f"{self.gpc3}/medio_transporte"),
        "otro_medio_transporte": data.get(f"{self.gpc3}/otro_medio_transporte"),
        #"": data.get(f"{self.gpc3}/"),
        }
        
        return datos_filtrados_vivienda