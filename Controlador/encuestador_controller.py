from flask import Blueprint, request, jsonify, render_template
from Servicios.encuestador_service import EncuestadorService
from bson import ObjectId
from bson.errors import InvalidId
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




@encuestador_bp.route("/api/encuestados", methods=["GET"])
def obtener_encuestados():
    try:
        db = get_db()
        encuestados = list(db.encuestados.find({}, {"nombre": 1, "cedula": 1}))
        
        for encuestado in encuestados:
            encuestado["id"] = str(encuestado["_id"])
            del encuestado["_id"]
        
        return jsonify(encuestados), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@encuestador_bp.route("/api/encuestado/<encuestado_id>", methods=["GET"])
def obtener_encuestado_completo(encuestado_id):
    try:
        # try:
        #     encuestado_oid = ObjectId(encuestado_id)
        # except InvalidId:
        #     return jsonify({"error": "ID no válido"}), 400

        db = get_db()
        
        encuestado = db.encuestados.find_one({"_id": encuestado_id})
        if not encuestado:
            return jsonify({"error": "Encuestado no encontrado"}), 404
        
        vivienda = db.Vivienda.find_one({"id_encuestado": encuestado_id}) or {}
        nucleos = list(db.nucleos_familiares.find({"id_encuestado": encuestado_id}))
        predios = list(db.predio.find({"id_encuestado": encuestado_id}))



        # vivienda = db.Vivienda.find_one({"id_encuestado": encuestado_oid}) or {}
        # nucleos = list(db.nucleos_familiares.find({"id_encuestado": encuestado_oid}))
        # predios = list(db.predio.find({"id_encuestado": encuestado_oid}))

        response = {
            "encuestado": {
                "id": str(encuestado["_id"]),
                "nombres_encuestado": encuestado.get("nombres_encuestado", ""),
                "tipo_documento": encuestado.get("tipo_documento", "")
            },
            "vivienda": vivienda,
            "nucleos_familiares": nucleos,
            "predios": predios
        }

        return jsonify(response), 200
    except Exception as e:
        return jsonify({"error": "Error interno", "detalle": str(e)}), 500

# Ruta para servir la página de encuesta
@encuestador_bp.route("/encuesta")
def encuesta():
    return render_template('Encuesta.html')

@encuestador_bp.route("/api/encuestados", methods=["GET"])
def listar_encuestados():
    try:
        db = get_db()
        encuestados = db.encuestados.find()
        resultado = []

        for e in encuestados:
            resultado.append({
                "id": str(e["_id"]),
                "nombres_encuestado": e.get("nombres_encuestado", ""),
                "tipo_documento": e.get("tipo_documento", "")
            })

        return jsonify(resultado), 200
    except Exception as e:
        return jsonify({"error": "Error interno", "detalle": str(e)}), 500


# @encuestador_bp.route("/encuestadores/<encuestador_id>/info-completa", methods=["GET"])
# def obtener_info_completa_encuestador(encuestador_id):
#     try:
#         db = get_db()
        
#         encuestador = db.encuestadores.find_one({"_id": ObjectId(encuestador_id)})
#         if not encuestador:
#             return jsonify({"error": "Encuestador no encontrado"}), 404

#         vivienda = db.vivienda.find_one({"id_encuestador": encuestador_id})
#         actividades = list(db.actividades.find({"id_encuestador": encuestador_id}))
#         nucleos = list(db.nucleos_familiares.find({"id_encuestador": encuestador_id}))
#         predios = list(db.predios.find({"id_encuestador": encuestador_id}))

#         return jsonify({
#             "encuestador": {
#                 "id": str(encuestador["_id"]),
#                 "nombre": encuestador.get("nombre"),
#                 "cedula": encuestador.get("cedula")
#             },
#             "vivienda": vivienda,
#             "actividades": actividades,
#             "nucleos_familiares": nucleos,
#             "predios": predios
#         }), 200

#     except Exception as e:
#         return jsonify({"error": "Error interno del servidor", "detalle": str(e)}), 500