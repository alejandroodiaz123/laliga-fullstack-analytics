/**
 * LaLiga Frontend - Aplicación JavaScript
 * 
 * Cliente frontend que consume la API REST de LaLiga.
 * Implementa sanitización de HTML para prevenir XSS.
 * 
 * @author Alejandro Díaz
 */

const API_URL = 'http://localhost:8000';

// Cargar equipos al iniciar
document.addEventListener('DOMContentLoaded', async () => {
    await cargarEquipos();
});

/**
 * Carga la lista de equipos desde la API al iniciar la página
 */
async function cargarEquipos() {
    try {
        const response = await fetch(`${API_URL}/equipos`);
        const data = await response.json();
        
        const select = document.getElementById('equipoSelect');
        data.equipos.forEach(equipo => {
            const option = document.createElement('option');
            option.value = equipo;
            option.textContent = equipo;
            select.appendChild(option);
        });
    } catch (error) {
        console.error('Error cargando equipos:', error);
        mostrarNotificacion('❌ Error conectando con la API. Asegúrate de que el backend esté corriendo.', 'error');
    }
}

/**
 * Carga los datos (estadísticas y partidos) del equipo seleccionado
 */
async function cargarDatos() {
    const equipo = document.getElementById('equipoSelect').value;
    if (!equipo) return;

    mostrarLoading(true);
    
    try {
        // Cargar estadísticas
        const statsResponse = await fetch(`${API_URL}/estadisticas/${equipo}`);
        const stats = await statsResponse.json();
        
        document.getElementById('totalGoles').textContent = stats.total_goles;
        document.getElementById('totalPartidos').textContent = stats.total_partidos;
        document.getElementById('victorias').textContent = stats.victorias;
        document.getElementById('promedioGoles').textContent = stats.promedio_goles;
        
        document.getElementById('estadisticas').style.display = 'block';
        
        // Cargar partidos
        const partidosResponse = await fetch(`${API_URL}/partidos/${equipo}`);
        const partidosData = await partidosResponse.json();
        
        mostrarPartidos(partidosData.partidos);
        document.getElementById('partidos').style.display = 'block';
        
    } catch (error) {
        console.error('Error cargando datos:', error);
        mostrarNotificacion('❌ Error obteniendo datos del equipo', 'error');
    } finally {
        mostrarLoading(false);
    }
}

/**
 * Renderiza la lista de partidos en el DOM de forma segura
 * @param {Array} partidos - Array de objetos con datos de partidos
 */
function mostrarPartidos(partidos) {
    const container = document.getElementById('partidosContainer');
    container.innerHTML = '';
    
    partidos.forEach(partido => {
        const resultClass = `result-${escapeHtml(partido.resultado)}`;
        const resultMap = {'W': '✅ Victoria', 'D': '🟡 Empate', 'L': '❌ Derrota'};
        const resultText = resultMap[partido.resultado] || escapeHtml(partido.resultado);
        
        const card = document.createElement('article');
        card.className = 'card';
        
        const gridDiv = document.createElement('div');
        gridDiv.className = 'grid';
        
        const col1 = document.createElement('div');
        const fecha = document.createElement('strong');
        fecha.textContent = partido.fecha;
        const temp = document.createElement('small');
        temp.textContent = partido.temporada;
        col1.appendChild(fecha);
        col1.appendChild(document.createElement('br'));
        col1.appendChild(temp);
        
        const col2 = document.createElement('div');
        col2.textContent = 'vs ';
        const rival = document.createElement('strong');
        rival.textContent = partido.rival;
        const local = document.createElement('small');
        local.textContent = partido.local === 'Home' ? '🏠 Local' : '✈️ Visitante';
        col2.appendChild(rival);
        col2.appendChild(document.createElement('br'));
        col2.appendChild(local);
        
        const col3 = document.createElement('div');
        const result = document.createElement('span');
        result.className = resultClass;
        result.textContent = resultText;
        const score = document.createElement('strong');
        score.textContent = `${partido.goles_favor} - ${partido.goles_contra}`;
        col3.appendChild(result);
        col3.appendChild(document.createElement('br'));
        col3.appendChild(score);
        
        gridDiv.appendChild(col1);
        gridDiv.appendChild(col2);
        gridDiv.appendChild(col3);
        card.appendChild(gridDiv);
        container.appendChild(card);
    });
}

/**
 * Muestra u oculta el indicador de carga
 * @param {boolean} show - true para mostrar, false para ocultar
 */
function mostrarLoading(show) {
    document.getElementById('loading').style.display = show ? 'block' : 'none';
}

/**
 * Escapa caracteres HTML para prevenir ataques XSS
 * @param {string} text - Texto a sanitizar
 * @returns {string} Texto escapado
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

/**
 * Muestra una notificación temporal en la pantalla
 * @param {string} mensaje - Mensaje a mostrar
 * @param {string} tipo - Tipo de notificación ('info' o 'error')
 */
function mostrarNotificacion(mensaje, tipo = 'info') {
    const notif = document.createElement('div');
    notif.className = `notification notification-${tipo}`;
    notif.textContent = mensaje;
    notif.style.cssText = 'position:fixed;top:20px;right:20px;padding:15px 20px;border-radius:8px;z-index:1000;animation:slideIn 0.3s;';
    
    if (tipo === 'error') {
        notif.style.backgroundColor = '#e74c3c';
        notif.style.color = 'white';
    }
    
    document.body.appendChild(notif);
    setTimeout(() => notif.remove(), 4000);
}
