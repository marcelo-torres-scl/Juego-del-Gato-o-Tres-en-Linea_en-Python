import os


def limpiar_pantalla() -> None:

    """Limpia la terminal de forma compatible con Windows, Linux y macOS."""

    os.system("cls" if os.name == "nt" else "clear")


def mostrar_tablero(tablero: list) -> None:

    """Limpia la consola y dibuja el tablero actualizado en la misma posición."""

    limpiar_pantalla()
    print("=== JUEGO DEL GATO (TRES EN LÍNEA) ===")
    print("Posiciones de referencia:")
    print(" 0 | 1 | 2 \n---|---|---\n 3 | 4 | 5 \n---|---|---\n 6 | 7 | 8 \n")
    print("Estado actual:")
    print(f" {tablero[0]} | {tablero[1]} | {tablero[2]} ")
    print("---|---|---")
    print(f" {tablero[3]} | {tablero[4]} | {tablero[5]} ")
    print("---|---|---")
    print(f" {tablero[6]} | {tablero[7]} | {tablero[8]} \n")


def verificar_victoria(t: list) -> bool:

    """Revisa si hay 3 casillas iguales seguidas que no sean vacías ('-')."""

    lineas_ganadoras = [
        # Filas
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        # Columnas
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        # Diagonales
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in lineas_ganadoras:
        if t[a] == t[b] == t[c] != "-":
            return True
    return False


def jugar_gato():

    """Motor principal del juego."""

    tablero = ["-" for _ in range(9)]
    jugador_actual = "X"
    turnos = 0
    mensaje_error = ""  # Variable para mostrar errores sin romper el redibujado

    while True:

        # Redibuja el tablero en la misma pantalla limpia

        mostrar_tablero(tablero)


        # Si hubo un error en la jugada anterior, se imprime justo abajo del tablero

        if mensaje_error:
            print(mensaje_error)
            mensaje_error = ""


        # Captura de la jugada

        try:
            posicion = int(
                input(f"Turno de [{jugador_actual}]. Elige posición (0-8): ")
            )
        except ValueError:
            mensaje_error = (
                "X Entrada no válida. Por favor escribe un número del 0 al 8."
            )
            continue

        if posicion < 0 or posicion > 8:
            mensaje_error = "X Posición fuera de rango. Elige entre 0 y 8."
            continue


        # Validación de casilla libre

        if tablero[posicion] == "-":
            tablero[posicion] = jugador_actual
            turnos += 1
        else:
            mensaje_error = "!!  Esa casilla ya está ocupada. Intenta con otra."
            continue


        # Verificación de Victoria

        if verificar_victoria(tablero):
            mostrar_tablero(tablero)
            print(f" ¡Felicidades! ¡El jugador [{jugador_actual}] ha ganado!")
            break


        # Verificación de Empate

        if turnos == 9:
            mostrar_tablero(tablero)
            print(" ¡Es un empate! No quedan más movimientos.")
            break


        # Cambio de Turno

        jugador_actual = "O" if jugador_actual == "X" else "X"


if __name__ == "__main__":
    jugar_gato()