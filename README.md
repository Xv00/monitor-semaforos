# Monitor de semáforos inteligentes

## Objetivo

Desarrollar un entorno de simulación para el monitoreo
de semáforos inteligentes, aplicando herramientas de
infraestructura, automatización y operaciones IT.

Fecha de inicio del proyecto: 16 de diciembre de 2026.

## Tecnologías utilizadas

- Linux (Ubuntu)
- Bash
- Python
- HTML, CSS y JavaScript
- Nginx
- Docker
- Docker Compose
- Git
- GitHub
- GitHub Actions

## Arquitectura

El proyecto utiliza dos contenedores Docker:

- Simulador: genera los estados de cinco semáforos
  cada cinco segundos mediante Python.
- Servidor web: utiliza Nginx para publicar el
  dashboard de monitoreo y los datos del simulador.

Ambos contenedores comparten un directorio de datos
mediante bind mounts.

El servidor web accede a los datos en modo de solo
lectura.

## Estados de monitoreo

Los semáforos pueden presentar los siguientes estados:

- OK: funcionamiento normal.
- WARNING: advertencia.
- CRITICAL: condición crítica.

También se monitorea:

- Conectividad ONLINE u OFFLINE.
- Estado de la luz.
- Fecha y hora de actualización.
- Antigüedad de los datos recibidos.

## Requisitos

- Git.
- Docker.
- Docker Compose v2.
- Python 3 para ejecutar el validador localmente.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/Xv00/monitor-semaforos.git
cd monitor-semaforos
```

Construir las imágenes e iniciar los servicios:

```bash
docker compose up -d --build
```

## Acceso al dashboard

Abrir en el navegador:

http://127.0.0.1:8080

## Operación y diagnóstico

Consultar el estado de los contenedores:

```bash
docker compose ps
```

Consultar los logs:

```bash
docker compose logs
```

Monitorear los logs en tiempo real:

```bash
docker compose logs -f
```

Detener los servicios:

```bash
docker compose down
```

## Health Checks

El servidor web verifica su disponibilidad HTTP.

El simulador verifica que el archivo JSON exista
y que su última modificación sea inferior a
15 segundos.

El dashboard también detecta datos desactualizados.

## Validación de datos

El script validar_json.py verifica:

- Sintaxis y estructura del JSON.
- Fecha de actualización.
- Cantidad de semáforos.
- Identificadores únicos.
- Campos obligatorios.
- Valores y combinaciones de estados permitidos.

Ejecutar la validación local:

```bash
python3 validar_json.py
```

Códigos de retorno:

- 0: validación exitosa.
- 1: error de validación.

## Integración continua (CI)

GitHub Actions ejecuta automáticamente un workflow
con cada push a la rama master.

El workflow realiza las siguientes tareas:

1. Descarga el repositorio.
2. Valida la configuración de Docker Compose.
3. Construye las imágenes Docker.
4. Inicia los contenedores.
5. Verifica los Health Checks.
6. Comprueba la disponibilidad HTTP.
7. Descarga los datos del simulador.
8. Valida el contenido del JSON.
9. Muestra los logs.
10. Detiene los servicios.

Los logs y la detención de los servicios se ejecutan
incluso cuando una validación falla.

## Script de informe

```bash
./informe.sh
```

## Próximas etapas

- Infraestructura como código con Terraform.
- Implementación de infraestructura en AWS.
- Monitoreo de infraestructura cloud.
- Despliegue automatizado (CD).

## Estado actual del proyecto

Entorno local funcional, contenerizado y versionado,
con pruebas automatizadas de integración continua.

Proyecto de formación práctica en infraestructura,
Cloud, DevOps y operaciones IT.


## Diagramas

### Componentes del proyecto

![Componentes](Documentacion/Infograf%C3%ADa%20del%20monitoreo%20de%20sem%C3%A1foros.png)

### Arquitectura: de Docker a AWS

![Arquitectura](Documentacion/Monitoreo%20de%20Sem%C3%A1foros_%20De%20Docker%20a%20AWS.png)