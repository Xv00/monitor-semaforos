#!/bin/bash

echo "===== INFORME DEL SISTEMA ====="

echo "--- MEMORIA RAM Y SWAP ---"
free -h

echo "--- ESPACIO EN DISCO ---"
df -h

echo "--- INTERFACES DE RED ---"
ip -br address show
