# utils/kobo_mapper.py
# mapeo de los campos de Kobo a los campos de la base de datos, para reducir lo que haya en kobo_controller.. por estetica y
# separar las responsabilidades
# se encarga de transformar datos

from typing import Dict, Any, Optional
from datetime import datetime

class KoboMapper:
    @staticmethod
    def map_encuestador(kobo_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mapea los datos del encuestador desde el formato Kobo"""
        return {
            "cedula_encuestador": kobo_data.get("group_sp9ki08/cedula_encuestador")
        }

    @staticmethod
    def map_encuestado(kobo_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mapea los datos del encuestado desde el formato Kobo"""
        return {
            "departamento_encuesta": kobo_data.get("group_sp9ki08/departamento_encuesta"),
            "municipio_encuesta": kobo_data.get("group_sp9ki08/municipio_encuesta_002"),
            "vereda": kobo_data.get("group_sp9ki08/vereda"),
            "tipo_territorio_encuesta": kobo_data.get("group_sp9ki08/tipo_territorio_encuesta"),
            "nombre_territorio_encuesta": kobo_data.get("group_sp9ki08/nombre_territorio_encuesta"),
            "nombres_encuestado": kobo_data.get("group_zm3rr83/nombres_encuestado"),
            "apellidos_encuestado": kobo_data.get("group_zm3rr83/apellidos_encuestado"),
            "tipo_documento": kobo_data.get("group_zm3rr83/tipo_documento"),
            "numero_documento": kobo_data.get("group_zm3rr83/numero_documento"),
            "estado_civil": kobo_data.get("group_zm3rr83/estado_civil"),
            "telefono_encuestado": kobo_data.get("group_zm3rr83/telefono_encuestado"),
            "correo_encuestado": kobo_data.get("group_zm3rr83/correo_encuestado"),
            "num_integrantes": KoboMapper._parse_int(kobo_data.get("group_zm3rr83/num_integrantes"))
        }

    @staticmethod
    def map_predio(kobo_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mapea los datos del predio desde el formato Kobo"""
        ubicacion_raw = kobo_data.get("group_sp9ki08/ubicacion_predio", "").split()
        return {
            "nombre_predio": kobo_data.get("group_sp9ki08/nombre_predio"),
            "ubicacion_predio": {
                "latitud": KoboMapper._parse_float(ubicacion_raw[0] if len(ubicacion_raw) > 0 else None),
                "longitud": KoboMapper._parse_float(ubicacion_raw[1] if len(ubicacion_raw) > 1 else None),
                "altitud": KoboMapper._parse_float(ubicacion_raw[2] if len(ubicacion_raw) > 2 else None),
                "precision": KoboMapper._parse_float(ubicacion_raw[3] if len(ubicacion_raw) > 3 else None)
            }
        }

    @staticmethod
    def map_nucleo_familiar(kobo_data: Dict[str, Any]) -> list:
        """Mapea los datos del núcleo familiar desde el formato Kobo"""
        nucleo_familiar = []
        if "group_zm3rr83/group_bz3ok18" in kobo_data and isinstance(kobo_data["group_zm3rr83/group_bz3ok18"], list):
            for integrante in kobo_data["group_zm3rr83/group_bz3ok18"]:
                nucleo_familiar.append({
                    "tipo_integrante": integrante.get("group_zm3rr83/group_bz3ok18/tipo_integrante"),
                    "otro_tipo_integrante": integrante.get("group_zm3rr83/group_bz3ok18/otro_tipo_integrante"),
                    "sexo_integrante": integrante.get("group_zm3rr83/group_bz3ok18/sexo_integrante"),
                    "edad_integrante": KoboMapper._parse_int(integrante.get("group_zm3rr83/group_bz3ok18/edad_integrante")),
                    "leer_escribir": integrante.get("group_zm3rr83/group_bz3ok18/leer_escribir"),
                    "nivel_escolaridad": integrante.get("group_zm3rr83/group_bz3ok18/nivel_escolaridad"),
                    "estudia_actualmente": integrante.get("group_zm3rr83/group_bz3ok18/estudia_actualmente"),
                    "recibe_ingreso": integrante.get("group_zm3rr83/group_bz3ok18/recibe_ingreso"),
                    "tiene_discapacidad": integrante.get("group_zm3rr83/group_bz3ok18/tiene_discapacidad"),
                    "grupo_etnico": integrante.get("group_zm3rr83/group_bz3ok18/grupo_etnico"),
                    "ocupacion_actual": integrante.get("group_zm3rr83/group_bz3ok18/ocupacion_actual")
                })
        return nucleo_familiar

    @staticmethod
    def map_encuesta_completa(kobo_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mapea todos los componentes de una encuesta Kobo a nuestro formato"""
        return {
            "encuestador": KoboMapper.map_encuestador(kobo_data),
            "encuestado": KoboMapper.map_encuestado(kobo_data),
            "predio": KoboMapper.map_predio(kobo_data),
            "nucleo_familiar": KoboMapper.map_nucleo_familiar(kobo_data),
            "_attachments": kobo_data.get("_attachments", [])
        }

    # Helpers para conversión de tipos
    @staticmethod
    def _parse_int(value: Any) -> Optional[int]:
        try:
            return int(value) if value is not None else None
        except (TypeError, ValueError):
            return None

    @staticmethod
    def _parse_float(value: Any) -> Optional[float]:
        try:
            return float(value) if value is not None else None
        except (TypeError, ValueError):
            return None