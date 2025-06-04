from flask import Blueprint, request, jsonify
from Servicios.encuestador_service import EncuestadorService
from bson import ObjectId
from config.database import get_db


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

@encuestador_bp.route("/encuestadores/<encuestador_id>/info-completa", methods=["GET"])
def obtener_info_completa_encuestador(encuestador_id):
    try:
        db = get_db()
        
        encuestador = db.encuestadores.find_one({"_id": ObjectId(encuestador_id)})
        if not encuestador:
            return jsonify({"error": "Encuestador no encontrado"}), 404

        vivienda = db.vivienda.find_one({"id_encuestador": encuestador_id})
        actividades = list(db.actividades.find({"id_encuestador": encuestador_id}))
        nucleos = list(db.nucleos_familiares.find({"id_encuestador": encuestador_id}))
        predios = list(db.predios.find({"id_encuestador": encuestador_id}))

        return jsonify({
            "encuestador": {
                "id": str(encuestador["_id"]),
                "nombre": encuestador.get("nombre"),
                "cedula": encuestador.get("cedula")
            },
            "vivienda": vivienda,
            "actividades": actividades,
            "nucleos_familiares": nucleos,
            "predios": predios
        }), 200

    except Exception as e:
        return jsonify({"error": "Error interno del servidor", "detalle": str(e)}), 500