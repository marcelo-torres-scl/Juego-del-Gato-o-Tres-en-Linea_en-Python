$(document).ready(function() {

    // Capturamos los elementos una sola vez para mejorar rendimiento
    const $audio = $('./audio/youve-got-mail.mp3');
    const $popup = $('#pop-up-mail');

    // Evento al hacer clic en el botón simulador
    $('#btnRecibirMail').on('click', function() {
        
        // 1. Resetear el audio al segundo 0 (por si le dan click muy rápido)
        $audio[0].currentTime = 0;
        
        // 2. Reproducir el audio nativo
        // .catch() evita errores si el navegador bloquea el autoplay antes de interactuar
        $audio[0].play().catch(function(error) {
            console.log("Interacción requerida por el navegador:", error);
        });

        // 3. Mostrar el aviso visual con un efecto de jQuery (slideDown)
        $popup.slideDown(400);
    });

    // Evento para cerrar la notificación en el botón OK
    $('#btnCerrarAviso').on('click', function() {
        $popup.slideUp(300);
    });
});