#!/bin/bash

echo "===== INFORME DEL SISTEMA ====="

echo "--- MEMORIA RAM Y SWAP ---"
free -h

UMBRAL_RAM=80

USO_RAM=$(free -m | awk '/^Mem:/ {printf "%.0f\n", ($2-$7)/$2*100}')

echo "Uso actual de RAM: $USO_RAM%"
echo "Umbral de alerta: $UMBRAL_RAM%"

if [ "$USO_RAM" -gt "$UMBRAL_RAM" ]; then
    echo "ALERTA: consumo elevado de memoria RAM"
else
    echo "OK: consumo normal de memoria RAM"
fi


echo "--- ESPACIO EN DISCO ---"
df -h

UMBRAL_DISCO=85

USO_DISCO=$(df -h / | awk 'NR==2 {print $5}' | tr -d '%')

echo "Uso actual de disco: $USO_DISCO%"
echo "Umbral de alerta: $UMBRAL_DISCO%"

if [ "$USO_DISCO" -gt "$UMBRAL_DISCO" ]; then
    echo "ALERTA: ocupacion elevada de disco"
else
    echo "OK: ocupacion normal de disco"
fi


echo "--- INTERFACES DE RED ---"
ip -br address show
