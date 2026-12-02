from typing import List, Literal

def move_reno(board, moves) -> Literal['fail', 'crash', 'success']:
    TABLERO = board.splitlines()[1:-1]
    ALTO = 0
    ANCHO = 0
    POS_INI = 0
    print (POS_INI)
    movimientos = moves.split()

    ALTO = len(TABLERO)
    ANCHO = len(TABLERO[0])

    for i,j in enumerate(TABLERO):
        print(f"i : {i}")
        print(f"j: {j}")

    if POS_INI < ANCHO or POS_INI > ANCHO or POS_INI < ALTO or POS_INI > ALTO:
        return 'fail'

            

    return 'fail'

board = """
.....
.*#.*
.@...
.....
"""

move_reno(board,"ddr")
