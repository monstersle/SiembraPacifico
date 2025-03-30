import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import Controlador
import Modelo
import Vista

from flask import Flask
from Controlador.Encuesta_Controlador import encuesta_bp

app = Flask(__name__)

# Registrar el blueprint para las rutas de encuesta
app.register_blueprint(encuesta_bp)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)