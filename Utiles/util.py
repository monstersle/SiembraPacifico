
import os


class Util:
    @staticmethod
    def primer_mun_no_null(datos, municipio_keys): # podria ir en utilidades
            """
            Retorna la primera clave de municipio con valor no nulo
            o None si ninguna existe.
            """
            for key in municipio_keys:
                if datos.get(key) is not None:
                    return key
                else:
                    print(f"El campo {key} es nulo")
            return None
        
    @staticmethod
    def get_attachment_url(filename, datos):  # podria ir en utilidades
        if not filename or "_attachments" not in datos:
            return None
        
        for att in datos["_attachments"]:
            att_filename = os.path.basename(att["filename"])
            if att_filename == filename or att_filename == os.path.basename(filename):                    
            # Devuelve la primera URL disponible:
                url = (
                    att.get('download_url') or          # Original
                    att.get('download_large_url') or    # Large
                    att.get('download_medium_url') or   # Medium
                    att.get('download_small_url')       # Small
                )
                return url
            print(f"No se encontró URL para el archivo: {filename}")
        return None
    
    @staticmethod
    def obtener_gp_etnico(integrante, gpcgi): #este es el que digo que podemos reusar, pero toca cranearlo xd
        """
        Retorna el grupo étnico del encuestado, porque esta la parte otro.
        """
        grupo_etnico = integrante.get(f"{gpcgi}/grupo_etnico")
        if grupo_etnico == "otro":
            return integrante.get(f"{gpcgi}/otro_grupo_etnico")
        else:
            print("selecciono grupo etnico")
            return grupo_etnico