import Controlador
import Vista

from pymongo import MongoClient

def conectar_bd():
    client = MongoClient('mongodb://localhost:27017/')
    db = client.siembra_pacifico
    return db.encuestas

def guardar_encuesta(datos_encuesta):
    coleccion = conectar_bd()
    coleccion.insert_one(datos_encuesta)
    print("Encuesta guardada en la base de datos.")
    