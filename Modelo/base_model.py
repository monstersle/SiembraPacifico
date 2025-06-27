from config.database import get_db, get_colombia_time
from pymongo import ASCENDING

class BaseModel:
    def __init__(self, collection_name, id_prefix):
        self.db = get_db()
        self.collection = self.db[collection_name]
        self.collection_name = collection_name
        self.id_prefix = id_prefix
        self.get_colombia_time = get_colombia_time()
        self.gpdb = 'group_datos_basicos'
        self.gpc1 = 'group_capitulo1'
        self.gpc2 = 'group_capitulo2'
        self.gpc3 = 'group_capitulo3'
        self.gpc4 = 'group_capitulo4'
        self.gpc5 = 'group_capitulo5'
        self.gpc6 = 'group_capitulo6'
        self.gpc7 = 'group_capitulo7'
        self.gpc8 = 'group_capitulo8'
        self.gpcgi= f"{self.gpc1}/group_integrante"
        self.gpcga= f"{self.gpc2}/group_informacion_predio"
        self._ensure_indexes()
        self._initialize_counter()

    def _ensure_indexes(self):
        pass  
    
    def _get_next_id(self):
        result = self.db["counters"].find_one_and_update(
            {"_id": self.collection_name},
            {"$inc": {"seq": 1}},
            return_document=True,
            upsert=True
        )
        return f"{self.id_prefix}{result['seq']}"

    
    def _get_colombia_time(self):
        return self.get_colombia_time

    def insertar(self, data, session=None):
        custom_id = self._get_next_id()
        data["_id"] = custom_id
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
        
    #contador para los registros en la bd
    def _initialize_counter(self):
        if not self.db["counters"].find_one({"_id": self.collection_name}):
            initial_seq = {
                #"encuestadores": 20250000,
                #"predios": 100000,
                #"encuestados": 300000
            }.get(self.collection_name, 1)  # Por defecto, inicia en 1

            self.db["counters"].insert_one({
                "_id": self.collection_name,
                "seq": initial_seq
            })
