from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Utiles.util import Util

util = Util()

class EncuestadoModel(BaseModel):

    def __init__(self):

        super().__init__("encuestados", "ENC")
        self.municipio_keys = [
        
        f"{self.gpdb}/municipio_encuesta_001", 
        f"{self.gpdb}/municipio_encuesta_002", 
        f"{self.gpdb}/municipio_encuesta_003", 
        f"{self.gpdb}/municipio_encuesta_004"]
    
    """"    
    def _ensure_indexes(self):
        self.collection.create_index(
            [("numero_documento", ASCENDING)],
            unique=False,
            name="idx_numero_documento"
        )
        self.collection.create_index(
            [("id_encuestador", ASCENDING)],
            name="idx_id_encuestador"
        )
        self.collection.create_index(
            [("fecha_creacion", ASCENDING)],
            name="idx_fecha_creacion"
        )
    """    

    def mapeo_encuestado(self, data: dict):
        municipio = Util.primer_mun_no_null(data, self.municipio_keys)
        #tipo_documento = Util.obtener_campo_otro(data, f"{self.gpc1}/tipo_documento", f"{self.gpc1}/otro_tipo_documento")
        tipo_documento, otro_tipo_documento = util.obtener_campo_otro(
            data,
            f"{self.gpc1}/tipo_documento",
            f"{self.gpc1}/otro_tipo_documento")
        datos_filtrados_encuestado = {
        "departamento_encuesta": data.get(f"{self.gpdb}/departamento_encuesta"),
        "municipio_encuesta": data.get((municipio)),
        "vereda": data.get(f"{self.gpdb}/vereda"),
        "tipo_territorio_encuesta": data.get(f"{self.gpdb}/tipo_territorio_encuesta"),
        "nombre_territorio_encuesta": data.get(f"{self.gpdb}/nombre_territorio_encuesta"),
        "nombres_encuestado": data.get(f"{self.gpc1}/nombres_encuestado"),
        "apellidos_encuestado": data.get(f"{self.gpc1}/apellidos_encuestado"),
        "tipo_documento": tipo_documento,
        **({"otro_tipo_documento": otro_tipo_documento} if otro_tipo_documento else {}),
        "numero_documento": data.get(f"{self.gpc1}/numero_documento"),
        "estado_civil": data.get(f"{self.gpc1}/estado_civil"),
        "telefono_encuestado": data.get(f"{self.gpc1}/telefono_encuestado"),
        "correo_encuestado": data.get(f"{self.gpc1}/correo_encuestado"),
        "num_integrantes": data.get(f"{self.gpc1}/num_integrantes")
        }
        return datos_filtrados_encuestado

    def buscar_por_numero_documento(self, numero_documento):
        return self.collection.find_one({"numero_documento": numero_documento})
    
    def buscar_por_encuestador(self, id_encuestador):
        return list(self.collection.find({"id_encuestador": id_encuestador}))
    
    def actualizar_imagen(self, encuestado_id, file_id):
        return self.actualizar_por_id(
            encuestado_id,
            {"imagen_id": file_id}
        )
        
