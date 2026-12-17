async function actualizarMonitor() {
    const monitor = document.getElementById("estado-monitor");

    try {
        const respuesta = await fetch("data/estado.json", {
            cache: "no-store"
        });

        if (!respuesta.ok) {
            throw new Error("Error HTTP: " + respuesta.status);
        }

        const datos = await respuesta.json();
        const semaforos = datos.semaforos;

        const fecha = new Date(datos.actualizacion);
        const antiguedad = (Date.now() - fecha.getTime()) / 1000;

        document.getElementById("actualizacion").textContent =
            fecha.toLocaleString("es-AR");

        if (antiguedad > 15) {
            monitor.textContent = "ALERTA - Datos desactualizados";
            monitor.className = "critical";
        } else {
            monitor.textContent = "ACTIVO";
            monitor.className = "ok";
        }

        let ok = 0;
        let warning = 0;
        let critical = 0;

        const panel = document.getElementById("semaforos");
        panel.innerHTML = "";

        for (const semaforo of semaforos) {
            if (semaforo.estado === "OK") ok++;
            if (semaforo.estado === "WARNING") warning++;
            if (semaforo.estado === "CRITICAL") critical++;

            const tarjeta = document.createElement("div");
            tarjeta.className =
                "semaforo " + semaforo.estado.toLowerCase();

            tarjeta.innerHTML = `
                <h2>${semaforo.id}</h2>

                <div class="luces">
                    <div class="luz rojo ${semaforo.luz === "ROJO" ? "activa" : ""}"></div>
                    <div class="luz amarillo ${semaforo.luz === "AMARILLO" ? "activa" : ""}"></div>
                    <div class="luz verde ${semaforo.luz === "VERDE" ? "activa" : ""}"></div>
                </div>

                <p>Luz: ${semaforo.luz}</p>
                <p>Conectividad: ${semaforo.conectividad}</p>
                <h3>${semaforo.estado}</h3>
            `;

            panel.appendChild(tarjeta);
        }

        document.getElementById("total-ok").textContent = ok;
        document.getElementById("total-warning").textContent = warning;
        document.getElementById("total-critical").textContent = critical;

    } catch (error) {
        monitor.textContent = "ERROR - Datos no disponibles";
        monitor.className = "critical";
        console.error(error);
    }
}

actualizarMonitor();
setInterval(actualizarMonitor, 5000);
