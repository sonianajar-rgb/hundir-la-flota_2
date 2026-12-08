import random
from variables import *
from clases import *

def colocar_barcos(tablero):
    """
    Coloca los barcos aleatoriamente en el tablero.

    Comprueba que los barcos no se salgan del tablero
    y que no ocupen casillas que ya estén ocupadas.
    """
    for tamano, cantidad in BARCOS.items():

        for i in range(cantidad):

            colocado = False

            while not colocado:

                fila = random.randint(0, TAMANO_TABLERO - 1)
                columna = random.randint(0, TAMANO_TABLERO - 1)

                direccion = random.choice(["H", "V"])

                posiciones = []

                for j in range(tamano):

                    if direccion == "H":
                        nueva_fila = fila
                        nueva_columna = columna + j

                    else:
                        nueva_fila = fila + j
                        nueva_columna = columna

                    if (nueva_fila >= TAMANO_TABLERO or
                        nueva_columna >= TAMANO_TABLERO):
                        break

                    posiciones.append((nueva_fila, nueva_columna))

                if len(posiciones) == tamano:

                    if all(tablero.tablero[f][c] == AGUA
                           for f, c in posiciones):

                        for f, c in posiciones:
                            tablero.tablero[f][c] = BARCO

                        colocado = True


def disparar(tablero, fila, columna):
    """
    Realiza un disparo en una casilla del tablero.

    Si hay un barco, lo marca como tocado.
    Si hay agua, marca el disparo como fallido.
    Si ya se había disparado en esa casilla, avisa al jugador.

    Devuelve:
        True: si el disparo ha acertado.
        False: si el disparo ha caído en el agua.
        None: si la casilla ya había sido utilizada.
    """
    if tablero.tablero[fila][columna] == BARCO:

        tablero.tablero[fila][columna] = TOCADO

        print(MENSAJE_TOCADO)

        return True

    elif tablero.tablero[fila][columna] == AGUA:

        tablero.tablero[fila][columna] = DISPARO_AGUA

        print(MENSAJE_AGUA)

        return False

    else:

        print("Ya has disparado en esa posición.")

        return None


def comprobar_ganador(barcos_restantes):
    """
    Comprueba si un jugador ha conseguido hundir todos los barcos.

    Parámetros:
        barcos_restantes: número de casillas de barco que quedan.

    Devuelve:
        True si no quedan barcos.
        False si todavía quedan barcos.
    """
    return barcos_restantes == 0


def turno_jugador(juego):
    """
    Gestiona el turno del jugador.

    Muestra los dos tableros, solicita las coordenadas
    del disparo y actualiza los barcos restantes.

    Si el jugador falla, el turno pasa a la máquina.
    """
    print("\nTU TABLERO:")
    juego.tablero_jugador.mostrar_tablero()

    print("\nTABLERO ENEMIGO:")
    juego.tablero_maquina.mostrar_tablero(ocultar_barcos=True)

    print("\nIntroduce las coordenadas del disparo:")

    try:
        fila = int(input("Fila (0-9): "))
        columna = int(input("Columna (0-9): "))

    except ValueError:
        print("Debes introducir números.")
        return

    if 0 <= fila < TAMANO_TABLERO and 0 <= columna < TAMANO_TABLERO:

        resultado = disparar(juego.tablero_maquina, fila, columna)

        if resultado is True:
            juego.barcos_restantes_maquina -= 1

        elif resultado is False:
            juego.turno = MAQUINA

    else:
        print("Coordenadas incorrectas.")


def turno_maquina(juego):
    """
    Gestiona el turno de la máquina.

    Selecciona aleatoriamente una casilla en la que todavía
    no se haya disparado y realiza el disparo.

    Si acierta, resta una casilla de barco.
    Si falla, el turno pasa al jugador.
    """
    casillas_disponibles = []

    for fila in range(TAMANO_TABLERO):
        for columna in range(TAMANO_TABLERO):

            if juego.tablero_jugador.tablero[fila][columna] in [AGUA, BARCO]:
                casillas_disponibles.append((fila, columna))

    fila, columna = random.choice(casillas_disponibles)

    print("\nLa máquina dispara en:", fila, columna)

    resultado = disparar(juego.tablero_jugador, fila, columna)

    if resultado is True:
        juego.barcos_restantes_jugador -= 1

    elif resultado is False:
        juego.turno = JUGADOR


def jugar():
    """
    Inicia y controla la partida de Hundir la Flota.

    Crea los tableros, coloca los barcos y alterna
    los turnos del jugador y de la máquina.

    La partida termina cuando uno de los dos jugadores
    pierde todos sus barcos.
    """
    print(MENSAJE_BIENVENIDA)

    juego = Juego()

    colocar_barcos(juego.tablero_jugador)
    colocar_barcos(juego.tablero_maquina)

    while not juego.fin_juego:

        if juego.turno == JUGADOR:

            turno_jugador(juego)

            if comprobar_ganador(juego.barcos_restantes_maquina):
                print(MENSAJE_GANADOR)
                juego.fin_juego = True

        else:

            turno_maquina(juego)

            if comprobar_ganador(juego.barcos_restantes_jugador):
                print(MENSAJE_PERDEDOR)
                juego.fin_juego = True


# INICIAR JUEGO
jugar()
