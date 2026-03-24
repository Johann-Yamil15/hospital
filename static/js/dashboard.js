// static/js/dashboard.js

// Lógica para abrir y cerrar modales en el DOM clásico (sin React)
function abrirModalNuevaCita() {
    document.getElementById('modalNuevaCita').classList.remove('hidden');
}

function cerrarModalNuevaCita() {
    document.getElementById('modalNuevaCita').classList.add('hidden');
}

// Aquí, más adelante, pondremos la lógica (usando Fetch API) para que al seleccionar 
// una especialidad en el formulario del modal, busque los doctores disponibles 
// hablando con una ruta de Django.