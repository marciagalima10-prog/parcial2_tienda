"""
busqueda.py
Algoritmos de búsqueda de productos.
"""


def busqueda_binaria_por_id(productos_ordenados, id_buscado):
    """Búsqueda binaria por id. O(log n).

    REQUISITO: `productos_ordenados` debe estar ordenada por id ascendente.
    Returns:
        (Producto | None, int): el producto encontrado (o None) y la cantidad
        de comparaciones realizadas.
    """
    bajo, alto = 0, len(productos_ordenados) - 1
    comparaciones = 0
    while bajo <= alto:
        medio = (bajo + alto) // 2
        actual = productos_ordenados[medio].id
        comparaciones += 1
        if actual == id_buscado:
            return productos_ordenados[medio], comparaciones
        if actual < id_buscado:
            bajo = medio + 1          # descartar la mitad izquierda
        else:
            alto = medio - 1          # descartar la mitad derecha
    return None, comparaciones


def busqueda_lineal_por_nombre(productos, subcadena):
    """Búsqueda lineal de productos cuyo nombre contenga `subcadena`. O(n · m).

    No distingue mayúsculas/minúsculas ("camisa" encuentra "Camisa de Algodón").
    Returns:
        list[Producto]: todos los productos que coinciden.
    """
    texto = subcadena.lower()
    return [p for p in productos if texto in p.nombre.lower()]
