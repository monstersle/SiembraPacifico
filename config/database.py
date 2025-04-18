import os
from dotenv import load_dotenv
from pymongo import MongoClient
import gridfs

load_dotenv()

class MongoDB:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.client = None
            cls._instance.db = None
            cls._instance.fs = None
            cls._instance.init_db()  # Inicializa la conexión automáticamente
        return cls._instance
    
    def init_db(self):
        """Inicializa la conexión a MongoDB"""
        try:
            self.client = MongoClient(os.getenv("MONGO_URI"))
            self.client.admin.command('ping')  # Test connection
            self.db = self.client[os.getenv("MONGO_DB_NAME")]
            self.fs = gridfs.GridFS(self.db)
            print("✅ Conexión a MongoDB establecida")
        except Exception as e:
            print(f"❌ Error conectando a MongoDB: {e}")
            raise
    
    def get_db(self):
        return self.db
    
    def get_fs(self):
        return self.fs
    
    def close_db(self):
        if self.client:
            self.client.close()
            print("🔌 Conexión a MongoDB cerrada")

# Instancia global
mongo = MongoDB()
get_db = mongo.get_db  # Función de conveniencia
get_fs = mongo.get_fs  # Función de conveniencia