from config.database import get_db
from Modelo.encuestadorModel import EncuestadorModel

class EncuestadorService:
    def __init__(self):
        #self.db = get_db() 
        self.model = EncuestadorModel()

    def crear_encuestador(self, data: dict):
        cedula = data.get("cedula")
        if not cedula:
            raise ValueError("La cédula es obligatoria.")

        # Validar si ya existe.. debe ir en validator
        existente = self.model.buscar_por_cedula(cedula)
        if existente:
            raise ValueError(f"Ya existe un encuestador con cédula {cedula}.")

        data.setdefault("activo", True)
        data.setdefault("conteo_encuestados", 0)

        result = self.model.insertar(data)
        return {"mensaje": "Encuestador creado exitosamente", "id": str(result.inserted_id)}

    def obtener_todos(self):
        return list(self.model.obtener_todos())

    def obtener_por_cedula(self, cedula: str):
        resultado = self.model.buscar_por_cedula(cedula)
        if not resultado:
            raise ValueError(f"No se encontró encuestador con cédula {cedula}")
        return resultado
