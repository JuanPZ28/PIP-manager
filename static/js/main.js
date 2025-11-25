let rutaCalculada = false;
// Esperar a que cargue el DOM
document.addEventListener('DOMContentLoaded', function() {
    
    // Botón de búsqueda de ruta con Dijkstra
    const btnBuscar = document.getElementById('btn-dijkstra-buscar');
    const selectDestino = document.getElementById('refugioDestino');
    
    if (btnBuscar && selectDestino) {
        btnBuscar.addEventListener('click', async function() {
            const destino = selectDestino.value;
            
            if (!destino) {
                alert('Por favor selecciona un refugio de destino');
                return;
            }
            const sonido = document.getElementById("vats");
            sonido.currentTime = 0;
            sonido.play();
            // Mostrar loading
            btnBuscar.textContent = 'Calculando...';
            btnBuscar.disabled = true;
            
            try {
                // Llamar a Flask

                const response = await fetch(`/calcular_ruta/${destino}`);
                const data = await response.json();
                
                if (data.error) {
                    alert('Error: ' + data.error);
                    return;
                }
                
                // Mostrar resultado
                mostrarResultado(data);
                
            } catch (error) {
                console.error('Error:', error);
                alert('Error al calcular la ruta');
            } finally {
                btnBuscar.textContent = 'Buscar ruta';
                btnBuscar.disabled = false;
            }
        });
    }
    
    function mostrarResultado(data) {
        // Crear o actualizar el contenedor de resultados
        let resultContainer = document.getElementById('resultado-dijkstra');
        
        if (!resultContainer) {
            resultContainer = document.createElement('div');
            resultContainer.id = 'resultado-dijkstra';
            resultContainer.className = 'resultado-ruta';
            
            // Insertar después de la sección de búsqueda
            const busquedaDiv = document.querySelector('.busqueda-ruta');
            busquedaDiv.parentNode.insertBefore(resultContainer, busquedaDiv.nextSibling);
        }
        
        // Construir HTML del resultado
        const caminoTexto = data.camino.map(nodo => `Refugio ${nodo}`).join(' → ');
        
        resultContainer.innerHTML = `
            <div class="resultado-info">
                <h3>Ruta óptima encontrada</h3>
                <p><strong>Origen:</strong> Refugio ${data.origen}</p>
                <p><strong>Destino:</strong> Refugio ${data.destino}</p>
                <p><strong>Distancia total:</strong> ${data.distancia} unidades</p>
                <p><strong>Camino:</strong> ${caminoTexto}</p>
            </div>
            <div class="resultado-imagen">
                <img src="data:image/png;base64,${data.imagen}" alt="Grafo de ruta" />
            </div>
        `;
        // Scroll suave al resultado
        resultContainer.scrollIntoView({ behavior: 'smooth', block: 'center' });
        rutaCalculada = true;
    }
    

    
});

//Sonido para botones hover
  // Selecciona todos los botones
  const botones = document.querySelectorAll("button");
  const combobox = document.querySelectorAll("select");
  const opcion= document.querySelectorAll("option");
  const hoverSound = document.getElementById("hover");
  const clickSound = document.getElementById("click");

  botones.forEach(boton => {
    boton.addEventListener("mouseenter", () => {
      hoverSound.currentTime = 0; // reinicia el sonido cada vez
      hoverSound.play();
    });
  
    boton.addEventListener("click", () => {
        clickSound.currentTime = 0;
        clickSound.play();
    });
 });

   combobox.forEach(combo => {
    combo.addEventListener("click", () => {
        hoverSound.currentTime = 0;
        hoverSound.play();
    });
});



//Presentacion de la tabla-Refugio 33 
function cargarTabla(orden) {
  fetch(`/tabla_refugio/${orden}`)
    .then(response => response.text())
    .then(html => {
      document.getElementById("tabla-refugio").innerHTML = html;
    });
}

// Cargar por defecto descendente al abrir la página
document.addEventListener("DOMContentLoaded", () => cargarTabla("desc"));

//Presentacion de la tabla-Tabla_transporte 

function cargarTabla_transporte() {
  fetch(`/tabla_transporte`)
    .then(response => response.text())
    .then(html => {
      const contenedor = document.getElementById("tabla-transporte");
      contenedor.innerHTML = html;
     //recargar sonidos para botones
     
      // Obtener sonidos
    });
}

//Cargar tabla de transporte al iniciar
document.addEventListener("DOMContentLoaded", () => cargarTabla_transporte());

function modificarTablas(elemento, cantidad, operacion) {
  fetch(`/tabla_transporte/${elemento}/${cantidad}/${operacion}`)
    .then(response => response.json())
    .then(data => {
      // Reemplaza el contenido de ambas tablas
      document.getElementById("tabla-transporte").innerHTML = data.tablaTransporte;
      document.getElementById("tabla-refugio").innerHTML = data.tablaRefugio;
        const botones = document.querySelectorAll("button");
        const combobox = document.querySelectorAll("select");
        const opcion= document.querySelectorAll("option");
        const hoverSound = document.getElementById("hover");
        const clickSound = document.getElementById("click");

        botones.forEach(boton => {
            boton.addEventListener("mouseenter", () => {
            hoverSound.currentTime = 0; // reinicia el sonido cada vez
            hoverSound.play();
            });
        
            boton.addEventListener("click", () => {
                clickSound.currentTime = 0;
                clickSound.play();
            });
        });
    });
}

function modificarDestino(destino) {

    const clickSound = document.getElementById("boton_completado");

    if (!destino) {
        alert('Por favor selecciona un refugio de destino');
        return;
    }

    if (!rutaCalculada) {
        alert('Primero debes calcular la ruta más corta antes de enviar los suministros');
        return;
    }

     fetch(`/tabla_transporte/${destino}`)
        .then(response => response.json())
        .then(data => {
            if (data.mensaje) {
                alert(data.mensaje);
                return; // detenemos aquí si no hay tabla
            }

            document.getElementById("tabla-transporte").innerHTML = data.tablaTransporte;

        document.getElementById("refugioDestino").value = "";
        clickSound.currentTime = 0;
        clickSound.play();
        alert('Recursos enviados');


        rutaCalculada= false;
        return;

    });
}
//Cargar tabla de transporte al iniciar
document.addEventListener("DOMContentLoaded", () => cargarTabla_transporte());

function Recursos(dias) {
    fetch(`/gasto_recursos/${dias}`)
        .then(response => response.json())
        .then(data => {

            document.getElementById("tabla-transporte").innerHTML = data.tablaTransporte;
            document.getElementById("tabla-refugio").innerHTML = data.tablaRefugio;

            let panel = document.getElementById("log-panel");

            data.mensajes.forEach(msg => {
                panel.innerHTML += msg + "<br>";
            });
            
            let panel_agotamiento = document.getElementById("agotamiento-panel");

            // Limpiamos el panel antes
            panel_agotamiento.innerHTML = "";

            data.mensajes_agotamiento.forEach(msg => {
                panel_agotamiento.innerHTML += msg + "<br>-------------------------------------";
            });

                    // auto scroll hacia abajo
            panel.scrollTop = panel.scrollHeight;
            panel_agotamiento.scrollTop = panel.scrollHeight;

                  // MOSTRAR EL DIA ACTUAL
            document.getElementById("dia-actual").innerText = data.dia_actual;

            // Reasignar sonidos
            const botones = document.querySelectorAll("button");
            const hoverSound = document.getElementById("hover");
            const clickSound = document.getElementById("click");

            botones.forEach(boton => {
                boton.addEventListener("mouseenter", () => {
                    hoverSound.currentTime = 0;
                    hoverSound.play();
                });

                boton.addEventListener("click", () => {
                    clickSound.currentTime = 0;
                    clickSound.play();
                });
            });

        });
}
