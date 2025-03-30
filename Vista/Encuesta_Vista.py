import Controlador
import Modelo

from flask import jsonify

def mostrar_datos_recibidos(datos_encuesta):
    # Muestra los datos en consola (luego podrías moverlo a guardar en base de datos)
    print(datos_encuesta)
    return jsonify({"message": "Datos recibidos correctamente"}), 200

def error_formato_json():
    return jsonify({"error": "Los datos no están en formato JSON"}), 400