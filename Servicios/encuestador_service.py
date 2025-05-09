from config.database import get_db
from Modelo.encuestadorModel import EncuestadorModel

class EncuestadorService:
    def __init__(self):
        #self.db = get_db() 
        self.encuestador_model = EncuestadorModel()

    def crear_encuestador(self, data: dict):
        cedula_encuestador = data.get("cedula_encuestador")
        if not cedula_encuestador:
            raise ValueError("La cédula es obligatoria.")

        # Validar si ya existe.. debe ir en validator
        existente = self.encuestador_model.buscar_por_cedula(cedula_encuestador)
        if existente:
            raise ValueError(f"Ya existe un encuestador con cédula {cedula_encuestador}.")

        data.setdefault("activo", True)
        data.setdefault("conteo_encuestados", 0)

        result = self.encuestador_model.insertar(data)
        return {"mensaje": "Encuestador creado exitosamente", "id": str(result.inserted_id)}

    def obtener_todos(self):
        return list(self.encuestador_model.obtener_activos())

    def obtener_por_cedula(self, cedula_encuestador: str):
        resultado = self.encuestador_model.buscar_por_cedula(cedula_encuestador)
        if not resultado:
            raise ValueError(f"No se encontró encuestador con cédula {cedula_encuestador}")
        return resultado
