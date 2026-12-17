import json
import sys
from datetime import datetime

def error(mensaje):
    print(f"ERROR: {mensaje}")
    sys.exit(1)

ruta = sys.argv[1] if len(sys.argv) > 1 else "data/estado.json"

try:
    with open(ruta) as archivo:
        datos = json.load(archivo)
except (OSError, ValueError) as e:
    error(f"No se pudo leer el JSON: {e}")

if not isinstance(datos, dict):
    error("Estructura principal incorrecta")

try:
    fecha = datetime.fromisoformat(datos["actualizacion"])
    if fecha.tzinfo is None:
        error("Fecha sin zona horaria")
except (KeyError, ValueError, TypeError):
    error("Fecha de actualizacion incorrecta")

semaforos = datos.get("semaforos")

if not isinstance(semaforos, list) or len(semaforos) != 5:
    error("Se esperaban cinco semaforos")

ids = set()

for semaforo in semaforos:

    if not isinstance(semaforo, dict):
        error("Semaforo con estructura incorrecta")

    for campo in ["id", "luz", "conectividad", "estado"]:
        if campo not in semaforo:
            error(f"Falta el campo {campo}")

    identificador = semaforo["id"]

    if identificador not in [f"SEM-{n:03d}" for n in range(1, 6)]:
        error("Identificador incorrecto")

    if identificador in ids:
        error(f"ID duplicado: {identificador}")

    ids.add(identificador)

    if semaforo["estado"] not in ["OK", "WARNING", "CRITICAL"]:
        error(f"Estado incorrecto: {identificador}")

    if semaforo["estado"] == "CRITICAL":
        if semaforo["conectividad"] != "OFFLINE":
            error(f"Conectividad incorrecta: {identificador}")

        if semaforo["luz"] != "DESCONOCIDO":
            error(f"Luz incorrecta: {identificador}")

    else:
        if semaforo["conectividad"] != "ONLINE":
            error(f"Conectividad incorrecta: {identificador}")

        if semaforo["luz"] not in ["VERDE", "AMARILLO", "ROJO"]:
            error(f"Luz incorrecta: {identificador}")

print("OK: JSON valido. Cinco semaforos verificados.")
sys.exit(0)
