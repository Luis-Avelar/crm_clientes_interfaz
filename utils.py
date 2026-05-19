import json
import os

ARCHIVO = "clientes.json"

def cargar_clientes():
    if not os.path.exists(ARCHIVO):
        return []
    with open(ARCHIVO, "r") as file:
        return json.load(file)

def guardar_clientes(clientes):
    with open(ARCHIVO, "w") as file:
        json.dump(clientes, file, indent=4)