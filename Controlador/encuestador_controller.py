from flask import Blueprint, request, jsonify
from Servicios.encuestador_service import EncuestadorService

encuestador_bp = Blueprint("encuestador_bp", __name__)
encuestador_service = EncuestadorService()

@encuestador_bp.route("/encuestadores", methods=["POST"])
def crear_encuestador():
    if not request.is_json:
        return jsonify({"error": "Se esperaba JSON"}), 400

    data = request.get_json()

    try:
        resultado = encuestador_service.crear_encuestador(data)
        return jsonify(resultado), 201
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        print("linea 20")
        return jsonify({"error": "Error interno del servidor", "detalles": str(e)}), 500

@encuestador_bp.route("/encuestadores", methods=["GET"])
def listar_encuestadores():
    try:
        lista = encuestador_service.obtener_todos()
        return jsonify(lista), 200
    except Exception as e:
        print("linea 29")
        return jsonify({"error": str(e)}), 500

@encuestador_bp.route("/encuestadores/<cedula_encuestador>", methods=["GET"])
def obtener_encuestador_por_cedula(cedula_encuestador):
    try:
        encuestador = encuestador_service.obtener_por_cedula(cedula_encuestador)
        return jsonify(encuestador), 200
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 404
    except Exception as e:
        print("linea 40")
        return jsonify({"error": str(e)}), 500
