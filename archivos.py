import os
import json
from typing import Any

def leer_json(nombre_archivo:str) -> Any:
    if type(nombre_archivo) == str and os.path.exists(nombre_archivo):
        with open(nombre_archivo,"r",encoding="utf-8") as archivo:#A veces rompe el .json por poner el encoding utf-8, en caso de que les ocurra, sacar el encoding
            return json.load(archivo)
    else:
        return None

