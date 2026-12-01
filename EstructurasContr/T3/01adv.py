# Problema 2 

def draw_table(array_obj, sort_by):
    if len(array_obj) == 0:
        return

    filas_ordenadas = list(array_obj)

    for i in range(len(filas_ordenadas)):
        for j in range(i + 1, len(filas_ordenadas)):
            if filas_ordenadas[i][sort_by] > filas_ordenadas[j][sort_by]:
                aux = filas_ordenadas[i]
                filas_ordenadas[i] = filas_ordenadas[j]
                filas_ordenadas[j] = aux

    claves = list(filas_ordenadas[0].keys())
    anchos = []

    for i in range(len(claves)):
        clave = claves[i]
        letra = chr(65 + i)
        max_len = len(letra)

        for k in range(len(filas_ordenadas)):
            texto = str(filas_ordenadas[k][clave])
            if len(texto) > max_len:
                max_len = len(texto)

        anchos.append(max_len)

    partes_borde = []
    for i in range(len(anchos)):
        partes_borde.append("-" * (anchos[i] + 2))
    borde = "+" + "+".join(partes_borde) + "+"

    print(borde)
    cabecera_celdas = []
    for i in range(len(anchos)):
        letra = chr(65 + i)
        cabecera_celdas.append(" " + letra.ljust(anchos[i]) + " ")
    print("|" + "|".join(cabecera_celdas) + "|")
    print(borde)

    for i in range(len(filas_ordenadas)):
        celdas = []
        for j in range(len(claves)):
            clave = claves[j]
            texto = str(filas_ordenadas[i][clave])
            celdas.append(" " + texto.ljust(anchos[j]) + " ")
        print("|" + "|".join(celdas) + "|")

    print(borde)


draw_table(
    [
        {"name": "Charlie", "city": "New York"},
        {"name": "Alice", "city": "London"},
        {"name": "Bob", "city": "Paris"}
    ],
    "name"
)

draw_table(
    [
        {"gift": "Book", "quantity": 5},
        {"gift": "Music CD", "quantity": 1},
        {"gift": "Doll", "quantity": 10}
    ],
    "quantity"
)