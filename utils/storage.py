import os, json
from json import JSONDecodeError

def leer_archivo(ruta):
    try:
        with open(ruta,"r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, JSONDecodeError):
        return []

def escribir_archivo(data, ruta):
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)