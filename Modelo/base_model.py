from config.database import get_db
from pymongo import ASCENDING
from datetime import datetime

class BaseModel:
    def __init__(self, collection_name, id_prefix):
        self.db = get_db()
        self.collection = self.db[collection_name]
        self.collection_name = collection_name
        self.id_prefix = id_prefix
        self._ensure_indexes()

    def _ensure_indexes(self):
        pass  # Las subclases deben implementar si necesitan índices adicionales

    def _generar_id_personalizado(self):
        current_year = datetime.now().year
        count = self.collection.count_documents({})
        return f"{self.id_prefix}{current_year}{str(count).zfill(4)}"

    def insertar(self, data, session=None):
        new_id = self._generar_id_personalizado()
        data["_id"] = new_id
        data[f"id_{self.collection_name}"] = new_id
        data["fecha_creacion"] = datetime.now()
        data["fecha_actualizacion"] = datetime.now()
        return self.collection.insert_one(data, session=session)

    def buscar_por_id(self, custom_id):
        return self.collection.find_one({"_id": custom_id})

    def actualizar_por_id(self, custom_id, data, session=None):
        data["fecha_actualizacion"] = datetime.now()
        return self.collection.update_one(
            {"_id": custom_id},
            {"$set": data},
            session=session
        )