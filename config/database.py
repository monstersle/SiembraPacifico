import os
from dotenv import load_dotenv
from pymongo import MongoClient
import pytz
from datetime import datetime

load_dotenv()

class MongoDB:
    _instance = None
    colombia_tz = pytz.timezone('America/Bogota')
    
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
            self.client = MongoClient(
                os.getenv("MONGO_URI"),
                tz_aware=True,
                tzinfo=self.colombia_tz                
                )
            self.client.admin.command('ping')  # Test connection
            self.db = self.client[os.getenv("MONGO_DB_NAME")]
            print("✅ Conexión a MongoDB establecida")
        except Exception as e:
            print(f"❌ Error conectando a MongoDB: {e}")
            raise
    
    def get_db(self):
        return self.db
    
    def get_colombia_time(self):
        """Retorna la hora actual en Colombia como datetime naive"""
        now = datetime.now(self.colombia_tz)
        return datetime(
            now.year, now.month, now.day,
            now.hour, now.minute, now.second, now.microsecond
        )
    
    def close_db(self):
        if self.client:
            self.client.close()
            print("🔌 Conexión a MongoDB cerrada")

# Instancia global
mongo = MongoDB()
get_db = mongo.get_db  # Función de conveniencia
get_colombia_time = mongo.get_colombia_time  # Función de conveniencia