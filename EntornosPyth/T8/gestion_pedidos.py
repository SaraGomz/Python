"""Gestión sencilla de inventario, pedidos y presupuestos de una papelería.

Versión refactorizada del programa original. Mantiene el mismo
comportamiento y la misma salida por pantalla, pero con nombres
descriptivos, sin código duplicado, sin variables globales mutables y
con documentación en todas las funciones.
"""

from dataclasses import dataclass

IVA = 0.21  # 21 % de IVA (el comentario original decía 18 %, que era erróneo)
UNIDADES_PARA_DESCUENTO = 10
DESCUENTO_OFICINA = 0.15
DESCUENTO_GENERAL = 0.10
STOCK_MINIMO = 5
CATEGORIA_OFICINA = "oficina"


@dataclass
class Producto:
    """Producto del inventario."""

    nombre: str
    precio: float
    stock: int
    categoria: str


Inventario = dict[str, Producto]
Linea = tuple[str, int]  # (nombre del producto, unidades)


def cargar_inventario(texto: str) -> Inventario:
    """Crea el inventario a partir de un texto con un producto por línea.

    Formato de cada línea: ``nombre;precio;stock;categoria``.

    Args:
        texto: Texto con los productos separados por saltos de línea.

    Returns:
        Diccionario que asocia el nombre de cada producto con su
        ``Producto``. Las líneas con formato incorrecto se avisan por
        pantalla y se ignoran.
    """
    inventario: Inventario = {}
    for linea in texto.split("\n"):
        try:
            nombre, precio, stock, categoria = linea.split(";")
            inventario[nombre] = Producto(nombre, float(precio), int(stock), categoria)
        except ValueError:
            print(f"linea incorrecta: {linea}")
    return inventario


def calcular_importe_linea(producto: Producto, unidades: int) -> float:
    """Calcula el importe (sin IVA) de una línea de pedido.

    A partir de 10 unidades se aplica un 15 % de descuento a la categoría
    «oficina» y un 10 % al resto.

    Args:
        producto: Producto solicitado.
        unidades: Número de unidades pedidas.

    Returns:
        Importe de la línea sin IVA.
    """
    importe = producto.precio * unidades
    if unidades >= UNIDADES_PARA_DESCUENTO:
        if producto.categoria == CATEGORIA_OFICINA:
            return importe * (1 - DESCUENTO_OFICINA)
        return importe * (1 - DESCUENTO_GENERAL)
    return importe


def procesar_pedido(inventario: Inventario, pedido: list[Linea]) -> float:
    """Procesa un pedido descontando el stock de los productos servidos.

    Las líneas de productos inexistentes o sin stock suficiente se
    avisan por pantalla y no se cobran.

    Args:
        inventario: Inventario que se actualiza con la venta.
        pedido: Lista de líneas ``(nombre, unidades)``.

    Returns:
        Importe total del pedido sin IVA.
    """
    total = 0.0
    for nombre, unidades in pedido:
        producto = inventario.get(nombre)
        if producto is None:
            print(f"Producto {nombre} no existe")
        elif producto.stock < unidades:
            print(f"No hay stock de {producto.nombre}")
        else:
            total += calcular_importe_linea(producto, unidades)
            producto.stock -= unidades
    return total


def calcular_presupuesto(inventario: Inventario, lineas: list[Linea]) -> float:
    """Calcula un presupuesto sin modificar el stock.

    Los productos que no existen se ignoran.

    Args:
        inventario: Inventario consultado.
        lineas: Lista de líneas ``(nombre, unidades)``.

    Returns:
        Importe estimado sin IVA.
    """
    return sum(
        calcular_importe_linea(inventario[nombre], unidades)
        for nombre, unidades in lineas
        if nombre in inventario
    )


def aplicar_iva(importe: float) -> float:
    """Devuelve el importe con el IVA incluido (sin redondear)."""
    return importe * (1 + IVA)


def avisar_stock_bajo(inventario: Inventario) -> None:
    """Muestra un aviso por cada producto con menos de 5 unidades."""
    for producto in inventario.values():
        if producto.stock < STOCK_MINIMO:
            print(
                f"ATENCION: poco stock de {producto.nombre} "
                f"({producto.stock} unidades)"
            )


def mostrar_informe(
    inventario: Inventario, total_sin_iva: float, pedidos_procesados: int
) -> None:
    """Imprime el informe final de ventas y estado del inventario.

    Args:
        inventario: Inventario actual.
        total_sin_iva: Facturación acumulada sin IVA.
        pedidos_procesados: Número de pedidos atendidos.
    """
    print("=== INFORME ===")
    print(f"Total sin IVA: {round(total_sin_iva, 2)} euros")
    print(f"Total con IVA: {round(aplicar_iva(total_sin_iva), 2)} euros")
    print(f"Pedidos procesados: {pedidos_procesados}")
    for producto in inventario.values():
        print(
            f"{producto.nombre} - {producto.categoria} - "
            f"{producto.stock} unidades - {producto.precio} euros"
        )
    print("=== FIN INFORME ===")


def main() -> None:
    """Ejecuta un ejemplo completo: carga, pedidos, presupuesto e informe."""
    inventario = cargar_inventario(
        "boligrafo;1.2;100;oficina\n"
        "cuaderno;2.5;40;oficina\n"
        "mochila;25;8;ocio\n"
        "rotulador;1.8;3;oficina\n"
        "linea mala"
    )
    pedidos = [
        [("boligrafo", 20), ("mochila", 2)],
        [("cuaderno", 5), ("grapadora", 1)],
        [("mochila", 10), ("rotulador", 4)],
    ]

    total_facturado = 0.0
    for pedido in pedidos:
        importe = procesar_pedido(inventario, pedido)
        total_facturado += importe
        print(
            f"Pedido de {len(pedido)} lineas, importe: {round(importe, 2)} euros "
            f"({round(aplicar_iva(importe), 2)} con IVA)"
        )

    presupuesto = calcular_presupuesto(
        inventario, [("boligrafo", 50), ("cuaderno", 12)]
    )
    print("Presupuesto estimado:", presupuesto)
    avisar_stock_bajo(inventario)
    mostrar_informe(inventario, total_facturado, len(pedidos))


if __name__ == "__main__":
    main()
