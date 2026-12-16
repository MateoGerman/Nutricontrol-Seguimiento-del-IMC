"""Capa de datos: lectura y escritura en un archivo JSON."""
import json
import os

ARCHIVO = "personas.json"


def cargar_personas():
    if os.path.exists(ARCHIVO):
        try:
            with open(ARCHIVO, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("El archivo de datos está dañado. Se inicia vacío.")
    return []


def guardar_personas(personas):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(personas, f, indent=2, ensure_ascii=False)
