# models/gridfsModel.py

from config.database import get_fs

class GridFSModel:
    def __init__(self):
        self.fs = get_fs()

    def guardar_imagen(self, contenido: bytes, filename: str, mimetype: str):
        return self.fs.put(contenido, filename=filename, contentType=mimetype)

    def obtener_imagen(self, file_id):
        return self.fs.get(file_id)
