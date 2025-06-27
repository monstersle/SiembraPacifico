
import os
import re
from typing import Any, Dict, List, Optional, Tuple, Union


class Util:
    TERMINOS_OTRO = {
        "otro", "otra", "otros", "otras",
        "otro_municipio", "otros_sistemas",
        "oi_a_f", "oi_p", "oi_na_np_nf",
        "otro_municipio"
        }
    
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
        
        """
        SELECCION UNICA
        Retorna el campo otro esto es para el caso.. ejemplo documento de iidentidad: otro
        y el valor del campo_otro si existe.
        Estaria rertornando tambien el detalle de otro, es decir el siguiente campo.
        Args:
            data: Diccionario con los datos.
            campo: Clave del campo principal (ej. "documento_identidad").
            campo_otro: Clave del campo adicional (ej. "otro_documento_identidad").
        """
        valor = data.get(campo)
        
        if Util.TERMINOS_OTRO and campo_otro in data:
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
        """
        Abre una lista, separa por split e inserta el campo y el campo_otro si este existe.
        Es para el caso en que no hay campo otros, es decir no guarda lo del campo siguiente que es otro.
        """
        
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
    def agregar_a_lista_con_otro(datos, campo_inicial, campo_otro):
        """
        Abre una lista, no compara condición, separa por caracter e inserta 
        el campo y el campo_otro si este existe.
        Elimina cualquier término de Util.TERMINOS_OTRO antes de agregar campo_otro.
        """
        
        campo_inicial_valor = datos.get(campo_inicial)
        valor_otro_valor = datos.get(campo_otro)
        
        # Si campo_inicial no tiene valor, no hay nada que procesar inicialmente.
        if not campo_inicial_valor:
            return None

        # Divide la cadena inicial en una lista de palabras
        # Usamos strip() para limpiar espacios extra antes y después.
        lista = [item.strip() for item in re.split(r'[ ,]+', campo_inicial_valor.strip()) if item.strip()]
        
        # Crear una nueva lista para los elementos que no son términos de "otro"
        nueva_lista = []
        encontrado_termino_otro = False

        for item in lista:
            if item in Util.TERMINOS_OTRO:
                encontrado_termino_otro = True
            else:
                nueva_lista.append(item)
        
        # Si se encontró algún término de "otro" y valor_otro existe, añadirlo
        if encontrado_termino_otro and valor_otro_valor:
            # Añade los elementos de valor_otro a la nueva_lista
            nuevos_elementos = [item.strip() for item in re.split(r'[ ,]+', valor_otro_valor.strip()) if item.strip()]
            nueva_lista.extend(nuevos_elementos)
                
        return nueva_lista if nueva_lista else None
        
    @staticmethod
    def agregar_si_es_otr(
        datos: Dict[str, Any],
        campo_inicial: str,
        campo_oi_a_f: Optional[str] = None,
        campo_oi_p: Optional[str] = None,
        campo_oi_na_np_nf: Optional[str] = None,
        campo_otro: Optional[str] = None 
    ) -> Tuple[Optional[Union[str, List[str]]], Optional[str]]:
        """Esta función inicialmente esta creada para el caso en el que se espera
        que haya multiples respuestas con opcion otro.
        Este es el caso de la pregunta actividad_predio,
        donde se espera de unos ya preestablecidos y un campo adicional que puede ser:
        oi_a_f, oi_p, oi_na_np_nf, otra... solo sera uno de esos, no varios a la vez.
        """
        
        detalle_raw = datos.get(campo_inicial)
        print(f"Detalle inicial: {detalle_raw}")
        
        if detalle_raw is None:
            # Si el detalle inicial es None, no hay nada que procesar
            return None, None, None, None, None
        
        # Convertimos el detalle a una cadena en minúsculas
        # y eliminamos espacios en blanco al inicio y al final
        detalle_procesado = str(detalle_raw).lower().strip()

        # Se obtieneb todos los valores potenciales y se asegura de que sean None o cadenas limpias
        valor_oi_a_f_limpio = str(datos.get(campo_oi_a_f)).strip() if campo_oi_a_f and datos.get(campo_oi_a_f) is not None else None
        valor_oi_p_limpio = str(datos.get(campo_oi_p)).strip() if campo_oi_p and datos.get(campo_oi_p) is not None else None
        valor_oi_na_np_nf_limpio = str(datos.get(campo_oi_na_np_nf)).strip() if campo_oi_na_np_nf and datos.get(campo_oi_na_np_nf) is not None else None
        valor_otro_limpio = str(datos.get(campo_otro)).strip() if campo_otro and datos.get(campo_otro) is not None else None
        
        # Encuentra el primer valor "verdadero" (no None y no cadena vacía)
        if detalle_procesado in Util.TERMINOS_OTRO:
            return (detalle_procesado, 
                    valor_oi_a_f_limpio, 
                    valor_oi_p_limpio, 
                    valor_oi_na_np_nf_limpio, 
                    valor_otro_limpio)
        else:
            return detalle_procesado, None, None, None, None        
    
    @staticmethod
    def agg_a_lista_anida_otro(
        datos: Dict[str, Any], 
        campo_condicion: Optional[str], 
        detalle_campo_condicion: Optional[str] = None,
        detalle_campo_otro: Optional[str] = None
        )->Tuple[str, Optional[Union[List[str], str]], Optional[str]]:
        
        """Esta es con condicion,
        ejemplo: campo_condicion = "si" o "no",


        Abre una lista dependiendo de la condición, separa por caracter e inserta 
        el campo y el campo_otro si este existe, manejando "otro/otra" con anidación.
        usado en el caso de fauna predio.
        
        Args:
            datos (Dict[str, Any]): Un diccionario que contiene los datos de entrada.
                                    Se espera que contenga las claves especificadas
                                    por 'campo_condición', 'detalle_campo_condicion'
                                    y 'detalle_campo_otro'.
            campo_condicion (Optional[str]):La clave del diccionario 'datos' que apunta a la cadena
                                            que contiene la lista de elementos a procesar.
            detalle_campo_condicion (Optional[str]): La clave del diccionario 'datos' que apunta a
                                            un campo adicional que contiene detalles
                                            sobre la condición.
            detalle_campo_otro (Optional[str]): La clave del diccionario 'datos' que apunta a un campo
                                            que contiene un valor adicional, que no se encuentra 
                                            parametrizado en la encuesta en especifico.
        """
        NO = "no"
        SI = "si"
        
        condicion_raw = datos.get(campo_condicion)
        condicion_procesada = str(condicion_raw).lower().strip() if condicion_raw is not None else NO

        if condicion_procesada == NO:
            return NO, None # Retorno ajustado a 2 elementos

        detalles_campo_condicion_val = datos.get(detalle_campo_condicion)
        
        if not detalles_campo_condicion_val:
            return SI, None # Retorno ajustado a 2 elementos
        
        detalles_procesados_str = str(detalles_campo_condicion_val).strip()

        valor_otro: Optional[str] = None
        if detalle_campo_otro:
            raw_otro = datos.get(detalle_campo_otro)
            if raw_otro is not None:
                valor_otro = str(raw_otro).strip()
        
        lista_elementos: List[str] = [
            item.lower() for item in re.split(r'[ ,]+', detalles_procesados_str) if item
        ]
        
        resultado_final_detalle: Optional[Union[List[str], str]] = None

        if "otro" in lista_elementos or "otra" in lista_elementos:
            elementos_filtrados = [
                item for item in lista_elementos if item not in ("otro", "otra")
            ]
            
            if valor_otro:
                # Si 'valor_otro' existe, lo anidamos.
                # Si no hay otros elementos además de "otro/otra", el 'valor_otro' es el resultado principal.
                if not elementos_filtrados:
                    resultado_final_detalle = valor_otro
                else: # Si hay otros elementos, se añade valor_otro a la lista existente
                    elementos_filtrados.append(valor_otro)
                    resultado_final_detalle = elementos_filtrados
            else:
                # Si "otro/otra" estaba en la lista pero no hay 'valor_otro',
                # se procesa solo los 'elementos_filtrados' restantes.
                if elementos_filtrados:
                    resultado_final_detalle = elementos_filtrados if len(elementos_filtrados) > 1 else elementos_filtrados[0]
                else:
                    resultado_final_detalle = None # Si solo había "otro/otra" y no valor_otro
        else:
            # Si no hay "otro" o "otra" en la lista de elementos
            if len(lista_elementos) > 1:
                resultado_final_detalle = lista_elementos
            elif len(lista_elementos) == 1:
                resultado_final_detalle = lista_elementos[0]
            else:
                resultado_final_detalle = None
                
        return condicion_procesada, resultado_final_detalle

            
    @staticmethod
    def agregar_a_lista_mul(
        datos: Dict[str, any],
        campo_lista:str
        )-> Union[List[str], str, None]:
        """abre una lista, separa por split e inserta,
        es para el caso de multiple respuesta, donde no hay respuesta otro/otra"""
        
        detalle : Optional[str] = datos.get(campo_lista)

        if detalle is None:
            return None # Si el detalle es None, no hay nada que procesar
        
        # Realizamos el split y luego verificamos la longitud de la lista 
        lista: List[str] = [item for item in re.split(r'[ ,]+', detalle.strip()) if item]

        if len(lista) >1:
            return lista
        elif len(lista) == 1:
            # Si solo hay un elemento, lo devolvemos como string
            return lista[0]
        else: #len(lista) == 0, esto ocurriría si re.split() produjera una lista vacía después del filtrado
            return None
        