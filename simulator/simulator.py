import json
import random
import time
import os
from datetime import datetime, timezone

while True:
    semaforos = []

    for numero in range(1, 6):
        estado = random.choices(
            ["OK", "WARNING", "CRITICAL"],
            weights=[80, 15, 5]
        )[0]

        semaforo = {
            "id": f"SEM-{numero:03d}",
            "luz": random.choice(["VERDE", "AMARILLO", "ROJO"]),
            "conectividad": "ONLINE",
            "estado": estado
        }

        if estado == "CRITICAL":
            semaforo["conectividad"] = "OFFLINE"
            semaforo["luz"] = "DESCONOCIDO"

        semaforos.append(semaforo)

    datos = {
        "actualizacion": datetime.now(timezone.utc).isoformat(),
        "semaforos": semaforos
    }

    with open("data/estado.tmp", "w") as archivo:
        json.dump(datos, archivo, indent=4)

    os.replace("data/estado.tmp", "data/estado.json")

    print("Estados actualizados", flush=True)

    time.sleep(5)
