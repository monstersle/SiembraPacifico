from config.database import get_db, get_colombia_time
from pymongo import ASCENDING

class BaseModel:
    def __init__(self, collection_name, id_prefix):
        self.db = get_db()
        self.collection = self.db[collection_name]
        self.collection_name = collection_name
        self.id_prefix = id_prefix
        self.get_colombia_time = get_colombia_time()
        self._ensure_indexes()

    def _ensure_indexes(self):
        pass  # Las subclases deben implementar si necesitan índices adicionales
    
    def _get_colombia_time(self):
        return self.get_colombia_time

    def insertar(self, data, session=None):
        data.update({
            "fecha_creacion": self._get_colombia_time(),
            "fecha_actualizacion": self._get_colombia_time()
        })
        return self.collection.insert_one(data, session=session)

    def buscar_por_id(self, custom_id):
        return self.collection.find_one({"_id": custom_id})

    def actualizar_por_id(self, custom_id, data, session=None):
        data["fecha_actualizacion"] = self._get_colombia_time()
        return self.collection.update_one(
            {"_id": custom_id},
            {"$set": data},
            session=session
        )