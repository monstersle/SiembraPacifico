import traceback
from Servicios.imagen_service import ImagenService
from config.database import get_db
from Modelo.encuestadorModel import EncuestadorModel
from Modelo.encuestadoModel import EncuestadoModel
from Modelo.predioModel import PredioModel
from Modelo.integrantesModel import IntegrantesModel
from Modelo.foto_documentoModel import FotoDocumentoModel
from Modelo.actividadModel import ActividadModel
from Modelo.actividad_generalModel import ActividadGeneralModel
from Modelo.predio_generalModel import PredioGeneralModel
from Modelo.ViviendaModel import viviendaModel
from Modelo.economia_familiarModel import EconomiaFamiliarModel
from Modelo.nucleo_familiarModel import NucleoFamiliarModel
from dotenv import load_dotenv

load_dotenv()

class EncuestaService:
    def __init__(self):
        # Inicializamos los modelos
        self.encuestador_model = EncuestadorModel()
        self.encuestado_model = EncuestadoModel()
        self.predio_model = PredioModel()
        
        
        
        
        
        self.nf_model = NucleoFamiliarModel()
        self.foto_documento_model = FotoDocumentoModel()
        self.imagen_service = ImagenService()
        self.actividad_model = ActividadModel()
        self.actividad_general_model = ActividadGeneralModel()
        self.vivienda_model = viviendaModel()
        self.Economia_familiar_Model = EconomiaFamiliarModel()
        self.NucleoFamiliar_model = NucleoFamiliarModel()

        
        # Obtenemos la conexión a la base de datos
        self.db = get_db()
        self.client = self.db.client  # Acceder al cliente desde la conexión

    def insertar_encuesta_completa(self, datos_encuesta: dict):

        try:
            # Iniciamos la sesión para la transacción
            with self.client.start_session() as session:
                with session.start_transaction():
                    # 1. Procesar encuestador
                    encuestador_data = datos_encuesta["encuestador"]
                    cedula_encuestador = encuestador_data.get("cedula_encuestador")

                    """"
                    encuestador_existente = self.encuestador_model.buscar_por_cedula(cedula_encuestador)
                    
                    if not encuestador_existente: #No sera necesario
                        raise ValueError(f"El encuestador con cédula {cedula_encuestador} no está registrado.")
                    
                    id_encuestador = encuestador_existente["cedula_encuestador"]
                    """
                    
                    
                    # 2. Procesar encuestado
                    encuestado_data = datos_encuesta["encuestado"]
                    numero_documento = encuestado_data.get("numero_documento")
                    
                    # Verificar si el encuestado ya existe
                    encuestado_existente = self.encuestado_model.buscar_por_numero_documento(numero_documento)
                    
                    if encuestado_existente:
                        # Actualizar el encuestado existente
                        self.encuestado_model.actualizar_por_numero_documento(
                            numero_documento,
                            encuestado_data,
                            session
                        )
                        id_encuestado = numero_documento
                        print(f"Encuestado actualizado: {id_encuestado}")
                    else:
                        # Insertar nuevo encuestado
                        self.encuestado_model.insertar(encuestado_data, session)
                        id_encuestado = numero_documento
                        print(f"Nuevo encuestado insertado: {id_encuestado}")
                    #encuestado_data["id_encuestador"] = id_encuestador #hace la relacion con el encuestador
                    
                    #self.encuestado_model.insertar(encuestado_data, session)
                    #id_encuestado = numero_documento#res_encuestado.inserted_id
                    
                    # Se inhabilito el llamado al servicios, es para hacer  pruebas locales
                    #4. Procesar imágenes del documento del encuestado si existe
                    #foto_doc_id = datos_encuesta.get("foto_doc_id")
                    #if foto_doc_id:
                    #    # Si ya tenemos un ID, es porque las imágenes fueron procesadas previamente
                    #    print(f"Referencias de fotos asociadas al encuestado: {foto_doc_id}")

                    # procesar predio
                    """predio_data = datos_encuesta["predio"] #nombre_predio
                    predio_data["id_encuestado"] = id_encuestado #hace la relacion con el encuestado
                    self.predio_model.insertar(predio_data, session)"""
                    
                    #5. procesar vivienda
                    vivienda_data = datos_encuesta["vivienda"] #nombre_vivienda
                    vivienda_data["id_encuestado"] = id_encuestado #hace la relacion con el encuestado
                    self.vivienda_model.insertar(vivienda_data, session)
                    
                    #6.procesar parte general de predios
                    predio_general_data = datos_encuesta["predios_general"] #nombre predio_general
                    predio_general_data["id_encuestado"] = id_encuestado #hace la relacion con el encuestado
                    resp_pred_gen = self.predio_general_model.insertar(predio_general_data, session)
                    id_predio_general = resp_pred_gen.inserted_id  # Obtener el ID del predio general insertado
                    
                    #7.procesar parte general de actividades
                    actividadGeneral_data = datos_encuesta["actividades_general"] #nombre actividades_general
                    actividadGeneral_data["id_predio"] = id_encuestado #hace la relacion con el predio
                    self.actividad_general_model.insertar(actividadGeneral_data, session)
                    
                    
                    
                    

                    # 4. Procesar núcleo familiares
                    for miembro in datos_encuesta.get("nucleo_familiar", []):
                        miembro["id_encuestado"] = id_encuestado #hace la relacion con el encuestado
                        self.nf_model.insertar(miembro, session) # inserta cada miembro del nucleo familiar
                    
                    # 9. Procesar nucleo predios
                    for predio in datos_encuesta.get("nucleo_predios", []):
                        predio_data = {k: v for k, v in predio.items() if k != "actividades"}  # Datos del predio sin las actividades
                        predio_data["id_encuestado"] = id_encuestado
                        predio_data["id_predio_general"] = id_predio_general  # Relacionar con el predio general
                        res_predio = self.predio_model.insertar(predio_data, session)
                        id_predio = res_predio.inserted_id #llamar el ID del predio insertado
                        
                        # 10. Procesar actividades productivas de este predio específico
                        actividades = predio.get("actividades", []) #pendiente de revisar 
                        for actividad in actividades:
                            actividad["id_actividad_general"] = id_actividad_general  # Relacion con la actividad general
                            actividad["id_predio"] = id_predio  # Relacion con el predio correcto
                            self.actividad_model.insertar(actividad, session)

                    # 11.procesar economia familiar
                    economia_familiar_data = datos_encuesta["economia_familiar"] #nombre_economía familiar
                    economia_familiar_data["id_encuestado"] = id_encuestado #hace la relacion con el encuestado
                    #economia_familiar_data["id_predio"] = id_predio #hace la relacion con el predio
                    self.Economia_familiar_Model.insertar(economia_familiar_data, session)
                    
                    
                    
                    
                    
                    # procesar integrantes
                    nucleo_familiar_data = datos_encuesta["nucleo_familiar"] #nombre_integrantes
                    nucleo_familiar_data["id_encuestado"] = id_encuestado #hace la relacion con el encuestado
                    nucleo_familiar_data["id_predio"] = id_predio #hace la relacion con el predio
                    self.NucleoFamiliar_model.insertar(nucleo_familiar_data, session)

                    # Actualizar contador del encuestador
                    self.encuestador_model.incrementar_conteo(cedula_encuestador, session)
                    print(f"Encuesta insertada con ID: {id_encuestado}")
                    
                    # Retornar resultado exitoso
                    return {"mensaje": "Encuesta registrada exitosamente", "id": str(id_encuestado)}

        except Exception as e:
            print(f"Error en insertar_encuesta_completa: {str(e)}")
            print(traceback.format_exc())
            return {"error": f"Error interno al procesar encuesta: {str(e)}", "tipo": "servidor"}