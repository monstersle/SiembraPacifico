from config.database import get_db
from Modelo.encuestadorModel import EncuestadorModel
from Modelo.encuestadoModel import EncuestadoModel
from Modelo.predioModel import PredioModel
from Modelo.nucleo_familiarModel import NucleoFamiliarModel
from Modelo.gridfsModel import GridFSModel

import requests
from bson.objectid import ObjectId

class EncuestaService:
    def __init__(self):
        # Inicializamos los modelos
        self.encuestador_model = EncuestadorModel()
        self.encuestado_model = EncuestadoModel()
        self.predio_model = PredioModel()
        self.nf_model = NucleoFamiliarModel()
        self.fs_model = GridFSModel()
        
        # Obtenemos la conexión a la base de datos
        self.db = get_db()
        self.client = self.db.client  # Accedemos al cliente desde la conexión

    def insertar_encuesta_completa(self, datos_encuesta: dict):
        encuesta_id = None
        file_id = None

        try:
            # Iniciamos sesión para la transacción
            with self.client.start_session() as session:
                with session.start_transaction():
                    # 1. Procesar encuestador
                    encuestador_data = datos_encuesta["encuestador"]
                    cedula_encuestador = encuestador_data.get("cedula_encuestador")

                    encuestador_existente = self.encuestador_model.buscar_por_cedula(cedula_encuestador)
                    if not encuestador_existente: #Aqui tengo el error
                        raise ValueError(f"El encuestador con cédula {cedula_encuestador} no está registrado.")
                    
                    id_encuestador = encuestador_existente["_id"]
                    
                    # 2. Procesar encuestado
                    encuestado_data = datos_encuesta["encuestado"]
                    encuestado_data["id_encuestador"] = id_encuestador
                    res_encuestado = self.encuestado_model.insertar(encuestado_data, session)
                    id_encuestado = res_encuestado.inserted_id
                    encuesta_id = id_encuestado

                    # 3. Procesar predio
                    predio_data = datos_encuesta["predio"]
                    predio_data["id_encuestado"] = id_encuestado
                    self.predio_model.insertar(predio_data, session)

                    # 4. Procesar núcleo familiares
                    for miembro in datos_encuesta.get("nucleo_familiar", []):
                        miembro["id_encuestado"] = id_encuestado
                        self.nf_model.insertar(miembro, session)

                    # 5. Actualizar contador del encuestador
                    self.encuestador_model.incrementar_conteo(cedula_encuestador, session)

            # 6. Procesar imagen fuera de la transacción (GridFS no es transaccional)
            if "_attachments" in datos_encuesta and len(datos_encuesta["_attachments"]) > 0:
                attachment = datos_encuesta["_attachments"][0]
                image_url = attachment["download_url"]
                filename = attachment["filename"]
                mimetype = attachment["mimetype"]

                response = requests.get(image_url)
                response.raise_for_status()

                file_id = self.fs_model.guardar_imagen(
                    contenido=response.content,
                    filename=filename,
                    mimetype=mimetype
                )

                # Actualizar encuestado con el ID de la imagen
                self.encuestado_model.actualizar_por_id(
                    encuesta_id,
                    {"imagen_id": file_id}
                )

            return {
                "mensaje": "Encuesta insertada exitosamente",
                "encuesta_id": str(encuesta_id),
                "imagen_id": str(file_id) if file_id else None
            }

        except requests.exceptions.RequestException as e:
            return {"error": f"Error al descargar la imagen: {str(e)}"}
        except ValueError as ve:
            return {"error": str(ve), "tipo": "validacion"}
        except Exception as e:
            return {"error": f"Error interno al procesar encuesta: {str(e)}", "tipo": "servidor"}