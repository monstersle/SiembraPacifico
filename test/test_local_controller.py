# test/test_local_controller.py
import json
import sys
import os

# Añade la ruta del directorio padre al sys.path para permitir la importación
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app

def test_recibir_datos_kobo():
    with app.test_client() as client:
        # 1. Cargar los datos JSON desde el archivo
        try:
            with open('test_data.json', 'r', encoding='utf-8') as f:
                data = json.load(f)
        except FileNotFoundError:
            print(f"❌ Error: No se encontró el archivo test_data.json")
            return
        except json.JSONDecodeError:
            print(f"❌ Error: El archivo test_data.json no contiene un JSON válido")
            return

        # 2. Enviar la petición POST al endpoint /recibir-datos-kobo
        response = client.post(
            '/recibir-datos-kobo',
            data=json.dumps(data),  # Convertir el diccionario Python a string JSON
            content_type='application/json'  # Indicar que el cuerpo de la petición es JSON
        )

        # 3. Imprimir información de la respuesta para depuración
        print("🔁 Respuesta del endpoint:", response.status_code)
        print("🧾 JSON de respuesta:", response.get_json())

        assert response.status_code == 201  # Verificar que la petición fue exitosa


if __name__ == '__main__':
    test_recibir_datos_kobo()
    print("✅ Prueba completada con éxito.")