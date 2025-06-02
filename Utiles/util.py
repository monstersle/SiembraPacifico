
import os
import re


class Util:
    @staticmethod
    def primer_mun_no_null(datos, municipio_keys):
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
    def get_attachment_url(filename, datos):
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
    def obtener_campo_otro(data, campo: str, campo_otro: str):
        valor = data.get(campo)
        if valor == "otro":
            valor_otro = data.get(campo_otro)
            return valor, valor_otro
        elif valor:
            return valor, None
        else:
            return None, None
    
    @staticmethod
    def obtener_condicional(data, campo_principal: str, campo_detalle: str):
        """
        Retorna una tupla con el valor principal y el detalle solo si el detalle tiene contenido.

        Args:
            data: Diccionario con los datos.
            campo_principal: Clave principal (ej. "recibe_ingreso").
            campo_detalle: Clave de detalle (ej. "cual_ingreso").

        Returns:
            (valor_principal, valor_detalle o None)
        """
        valor = data.get(campo_principal)
        detalle = data.get(campo_detalle)

        if detalle in [None, "", "null"]:
            detalle = None

        return valor, detalle

    @staticmethod
    def obtener_ocupacion(datos, campo_principal, campos_detalle):
        """
        Retorna la ocupación actual del integrante según las claves definidas en empleos_keys.
        Si el campo de ocupación es diferente a los de empleo_keys, retorna su valor normal.
        """
        tipo_ocupacion = datos.get(campo_principal)
        detalle_key = campos_detalle.get(tipo_ocupacion)
        if detalle_key in [None, "null", ""]:
            # Si no hay clave de detalle, retorna solo el tipo de ocupación
            return tipo_ocupacion, None
        detalle_valor = datos.get(detalle_key) if detalle_key else None
        
        return tipo_ocupacion, detalle_valor
        """return {
        "tipo_ocupacion": tipo_ocupacion,
        **({"detalle_ocupacion": detalle_valor} if detalle_valor else {})
        }"""
    
    @staticmethod
    def obtener_frec_predio(datos, vive_predio, frecuencia_predio, dias_frecuencia):
        """
        Retorna un diccionario con la frecuencia de uso del predio.
        Si 'vive_predio' es 'no', retorna None.
        """
        vive_predio = datos.get(vive_predio)
        frecuencia_predio = datos.get(frecuencia_predio)
        dias_frecuencia = datos.get(dias_frecuencia)
        
        if vive_predio == "si":
            if  frecuencia_predio == "permanente":
                return vive_predio, frecuencia_predio, None
            else:
                return vive_predio, frecuencia_predio, dias_frecuencia
            
        else:
            # Si 'vive_predio' no es "si" ni "no", retorna None para todos los campos
            return vive_predio, None, None

    @staticmethod
    def agregar_a_lista(datos, campo_condicion, campo_lista):
        """abre una lista, separa por split e inserta el campo y el campo_otro si este existe """
        
        condicion = datos.get(campo_condicion)
        detalle = datos.get(campo_lista)
        
        if condicion == "si" and detalle:
            lista = re.split(r'[ ,]+', detalle.strip())
            return condicion, lista if lista else None
        else:
            return condicion, None
        
    @staticmethod
    def agregar_a_lista_resp_multiple_b(datos, campo_lista, campo_a = None, campo_b = None):
        """
        Abre una lista, separa por split e inserta.
        Es para el caso de múltiples respuestas y campos opcionales adicionales.
        Siempre retorna una tupla de tres elementos: (campo_a, campo_b, detalle).
        """
        
        detalle = datos.get(campo_lista)
        a_valor = datos.get(campo_a) if campo_a else None
        b_valor = datos.get(campo_b) if campo_b else None
        
        if detalle:
            lista = re.split(r'[ ,]+', detalle.strip())
            return lista, a_valor, b_valor
        else:
            return None, a_valor, b_valor

    @staticmethod
    def agregar_a_lista_con_otro(datos, campo_condicion, campo_otro):
        """abre una lista, separa por caracter e inserta 
        el campo y el campo_otro si este existe """
        
        condicion = datos.get(campo_condicion)
        valor_otro  = datos.get(campo_otro)
        
        if "ninguno" not in condicion:
            lista = re.split(r'[ ,]+', condicion.strip())
            
            if "otro" in lista:
                lista.remove("otro")
                lista += re.split(r'[ ,]+', valor_otro.strip())
                
            condicion = "si"
            return condicion, lista if lista else None

        return condicion, None
    
    @staticmethod
    def agregar_a_lista_mul(datos, campo_lista):
        """abre una lista, separa por split e inserta,
        es para el caso de multiple respuesta"""
        
        detalle = datos.get(campo_lista)
        
        if detalle is not None:
            lista = re.split(r'[ ,]+', detalle.strip())
            return lista if lista else None