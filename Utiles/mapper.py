# utiles/mapper.py
# mapeo de los campos de Kobo a los campos de la base de datos, para reducir lo que haya en kobo_controller.. por estetica y
# separar las responsabilidades
# se encarga de transformar datos

from typing import Dict, Any

class Mapper:
    def __init__(self):
        self.gpdb = 'group_datos_basicos'
        self.gpc1 = 'group_capitulo1'
    
    def map_encuestador(self, kobo_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mapea los datos del encuestador desde el formato Kobo"""
        return {
            "cedula_encuestador": kobo_data.get(f"{self.gpdb}/cedula_encuestador")
            }

    def map_encuestado(self, kobo_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mapea los datos del encuestado desde el formato Kobo"""
        return {
            "departamento_encuesta": kobo_data.get("{self.gpc1}/departamento_encuesta"),
            "municipio_encuesta": kobo_data.get("{self.gpc1}/municipio_encuesta_002"),
            "vereda": kobo_data.get("{self.gpc1}/vereda"),
            "tipo_territorio_encuesta": kobo_data.get("{self.gpc1}/tipo_territorio_encuesta"),
            "nombre_territorio_encuesta": kobo_data.get("{self.gpc1}/nombre_territorio_encuesta"),
            "nombres_encuestado": kobo_data.get("{self.gpc1}/nombres_encuestado"),
            "apellidos_encuestado": kobo_data.get("{self.gpc1}/apellidos_encuestado"),
            "tipo_documento": kobo_data.get("{self.gpc1}/tipo_documento"),
            "numero_documento": kobo_data.get("{self.gpc1}/numero_documento"),
            "estado_civil": kobo_data.get("{self.gpc1}/estado_civil"),
            "telefono_encuestado": kobo_data.get("{self.gpc1}/telefono_encuestado"),
            "correo_encuestado": kobo_data.get("{self.gpc1}/correo_encuestado"),
            "num_integrantes": Mapper._parse_int(kobo_data.get("{self.gpc1}/num_integrantes"))
        }
    
    def map_predio(self, kobo_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mapea los datos del predio desde el formato Kobo"""
        ubicacion_predio = kobo_data.get("{self.gpc1}/ubicacion_predio")
        ubicacion_raw = ubicacion_predio.split()
        latitud, longitud, altitud, precision = ubicacion_raw
        return {
            "ubicacion_predio": {
                "latitud": latitud,
                "longitud": longitud,
                "altitud": altitud,
                "precision": precision
            }
        }
