#app.py
import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask
from Controlador.kobo_controller import encuesta_bp
from Controlador.encuestador_controller import encuestador_bp


def create_app():
    app = Flask(__name__, template_folder='Vista', static_folder='Vista/assets')
    #database.init_app(app)  # Inicializar la configuración y la conexión a la BD

    # Registrar el blueprint para las rutas de encuesta
    app.register_blueprint(encuesta_bp)
    app.register_blueprint(encuestador_bp)
    
    
    return app



app = create_app()

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
    
