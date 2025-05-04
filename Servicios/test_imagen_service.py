# test_imagen_service.py
from Servicios.imagen_service import ImagenService

def test_procesar_imagenes():
    # URLs de ejemplo
    URL_DELANTERA = "https://kc.kobotoolbox.org/media/original?media_file=estefany_murillo%2Fattachments%2F471af4e5640b47ebb3b4a03af2afcca1%2Fea5d179e-5f45-446e-889b-2b9e183e74ff%2F1746301058229.jpg"
    URL_TRASERA = "https://kc.kobotoolbox.org/media/original?media_file=estefany_murillo%2Fattachments%2F471af4e5640b47ebb3b4a03af2afcca1%2Fea5d179e-5f45-446e-889b-2b9e183e74ff%2F1746301069195.png"
    id_encuestado = "68168ad82a658b2facf6cf1f"
    
    servicio = ImagenService()
    
    try:
        foto_doc_id = servicio.procesar_documento_encuestado(
            id_encuestado=id_encuestado,
            foto_delantera_url=URL_DELANTERA,
            foto_trasera_url=URL_TRASERA
        )
        
        print(f"Proceso completado! ID del documento: {foto_doc_id}")
        return True
        
    except Exception as e:
        print(f"Error en el test: {str(e)}")
        return False

# Ejecutar el test
if __name__ == "__main__":
    test_procesar_imagenes()