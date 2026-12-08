from variables import *
class Tablero:

    def __init__(self):
        self.tablero = []

        for fila in range(TAMANO_TABLERO):
            fila_tablero = []

            for columna in range(TAMANO_TABLERO):
                fila_tablero.append(AGUA)

            self.tablero.append(fila_tablero)

    def mostrar_tablero(self, ocultar_barcos=False):
        # Mostrar el tablero sin enseñar los barcos si es necesario

        print("  ", end="")

        for columna in range(TAMANO_TABLERO):
            print(columna, end=" ")

        print()

        for i in range(TAMANO_TABLERO):
            print(i, end=" ")

            for j in range(TAMANO_TABLERO):

                simbolo = self.tablero[i][j]

                if ocultar_barcos and simbolo == BARCO:
                    simbolo = AGUA

                print(simbolo, end=" ")

            print()


class Juego:

    def __init__(self):
        self.tablero_jugador = Tablero()
        self.tablero_maquina = Tablero()

        self.turno = JUGADOR
        self.fin_juego = False

        self.barcos_restantes_jugador = TOTAL_CASILLAS_BARCO
        self.barcos_restantes_maquina = TOTAL_CASILLAS_BARCO

