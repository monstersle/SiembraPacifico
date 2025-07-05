from Modelo.base_model import BaseModel
from pymongo import ASCENDING
from Modelo.encuestadoModel import EncuestadoModel
from Utiles.util import Util



Encuestado_Model = EncuestadoModel()

util = Util()

class EconomiaFamiliarModel(BaseModel):
    def __init__(self):
        super().__init__("economiafamiliar", "EF")

    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_encuestado", ASCENDING)],
            name="idx_id_encuestado_predio"
        )
    
    def _ensure_indexes(self):
        self.collection.create_index(
            [("id_predio", ASCENDING)],
            name="idx_id_predio"
        )
    
    
    def mapeo_economia_familiar(self, data: dict):
         
          #fuente_credito = util.agregar_a_lista_con_otro(data, f"{self.gpc4}/fuente_credito", f"{self.gpc4}/otra_fuente_credito") 
          fuente_credito = util.agregar_a_lista_con_otro(data, f"{self.gpc4}/fuente_credito", f"{self.gpc4}/otra_fuente_credito")  
          aprobado_credito, destino_credito = util.agregar_a_lista(data, f"{self.gpc4}/aprobado_credito", f"{self.gpc4}/destino_credito") 
             
          datos_filtrados_economia_familiar = {
              
              
          # Mapeo de los campos del capitulo 4   
           
          "gastos_actividades": data.get(f"{self.gpc4}/group_gastos_familiares/gastos_actividades"),
          "gastos_ahorro": data.get(f"{self.gpc4}/group_gastos_familiares/gastos_ahorro"),
          "gastos_huertas": data.get(f"{self.gpc4}/group_gastos_familiares/gastos_huertas"),
          "gastos_consumo_familiar": data.get(f"{self.gpc4}/group_gastos_familiares/gastos_consumo_familiar"),
          "gastos_medicos": data.get(f"{self.gpc4}/group_gastos_familiares/gastos_medicos"),
          "gastos_pago_creditos": data.get(f"{self.gpc4}/group_gastos_familiares/gastos_pago_creditos"),
          "gastos_inversiones_vivienda": data.get(f"{self.gpc4}/group_gastos_familiares/gastos_inversiones_vivienda"),
          "otros_gastos": data.get(f"{self.gpc4}/group_gastos_familiares/otros_gastos"),
          "suma_gastos": data.get(f"{self.gpc4}/group_gastos_familiares/suma_gastos"),
          "ingresos_salario": data.get(f"{self.gpc4}/group_ingresos_familiares/ingresos_salario"),
          "ingresos_arriendos": data.get(f"{self.gpc4}group_ingresos_familiares/ingresos_arriendos"),
          "ingresos_pensiones": data.get(f"{self.gpc4}/group_ingresos_familiares/ingresos_pensiones"),
          "ingresos_pension_alimenticia": data.get(f"{self.gpc4}/group_ingresos_familiares/ingresos_pension_alimenticia"),
          "ingresos_otros_hogares": data.get(f"{self.gpc4}/group_ingresos_familiares/ingresos_otros_hogares"),
          "ingresos_subsidios": data.get(f"{self.gpc4}/group_ingresos_familiares/ingresos_subsidios"),
          "ingresos_jornales": data.get(f"{self.gpc4}/group_ingresos_familiares/ingresos_jornales"),
          "ingresos_actividades": data.get(f"{self.gpc4}/group_ingresos_familiares/ingresos_actividades"),
          "otros_ingresos": data.get(f"{self.gpc4}/group_ingresos_familiares/otros_ingresos"),
          "suma_ingresos": data.get(f"{self.gpc4}/group_ingresos_familiares/suma_ingresos"),
          "solicito_credito": data.get(f"{self.gpc4}/solicito_credito"),
          #"aprobado_credito": data.get(f"{self.gpc4}/aprobado_credito"),
          

          
          "aprobado_credito": aprobado_credito,
          
          **({"fuente_credito": fuente_credito} if fuente_credito else {}),
          **({"destino_credito": destino_credito} if destino_credito else {}),
          
          #"fuente_credito": data.get(f"{self.gpc4}/fuente_credito"),
          #"otra_fuente_credito": data.get(f"{self.gpc4}/otra_fuente_credito"),
          #"destino_credito": data.get(f"{self.gpc4}/destino_credito"),
          "otro_destino_credito": data.get(f"{self.gpc4}/otro_destino_credito"),
          "considera_pobre": data.get(f"{self.gpc4}/considera_pobre")         
          }
          return datos_filtrados_economia_familiar