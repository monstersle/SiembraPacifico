from pymongo import MongoClient
import os

# Conectar a MongoDB Atlas en lugar de localhost
def conectar_bd():
    # La cadena de conexión a MongoDB Atlas
    uri = os.getenv('MONGO_URI', 'mongodb+srv://monstersle:<MongoDB26>@cluster0.wtl3t.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0')
    
    client = MongoClient(uri)
    db = client.SiembraPacifico # Nombre de la base de datos
    return db.Siembra_Pacifico     # Nombre de la colección

    try:
        uri = os.getenv('MONGO_URI', 'mongodb+srv://monstersle:<MongoDB26>@cluster0.wtl3t.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0')
        client = MongoClient(uri)
        db = client.SiembraPacifico  # Asegúrate de que el nombre de la base de datos sea correcto
        print("Conexión a MongoDB exitosa")
        return db.Siembra_Pacifico  # Asegúrate de que el nombre de la colección sea correcto
    except Exception as e:
        print(f"Error al conectar a MongoDB: {e}")
        return None

def guardar_encuesta(datos_encuesta):
    coleccion = conectar_bd()
    
    # Inserta el documento y maneja las variaciones en el objeto JSON
    try:
        resultado = coleccion.insert_one(datos_encuesta)
        print(f"Encuesta guardada correctamente en la base de datos. ID: {resultado.inserted_id}")
    except Exception as e:
        print(f"Error al guardar la encuesta: {e}")

    