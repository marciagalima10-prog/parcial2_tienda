"""
ordenamiento.py
Algoritmos de ordenamiento genéricos: Merge Sort, Quick Sort y Heap Sort.

Todos reciben una lista y una función de comparación `cmp(a, b)` (ver producto.py),
por lo que sirven para ordenar objetos Producto por cualquier criterio
(precio, calificación, id) y también números simples.
Ninguno modifica la lista original: devuelven una lista nueva ordenada.
"""


# ----------------------------- MERGE SORT -----------------------------------
# Divide y vencerás. O(n log n) en todos los casos. Estable. Usa memoria extra O(n).

def merge_sort(lista, cmp):
    if len(lista) <= 1:
        return list(lista)
    medio = len(lista) // 2
    izquierda = merge_sort(lista[:medio], cmp)
    derecha = merge_sort(lista[medio:], cmp)
    return _mezclar(izquierda, derecha, cmp)


def _mezclar(izq, der, cmp):
    resultado = []
    i = j = 0
    while i < len(izq) and j < len(der):
        if cmp(izq[i], der[j]) <= 0:      # <= mantiene la estabilidad
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado


# ----------------------------- QUICK SORT -----------------------------------
# Divide y vencerás con pivote. O(n log n) promedio, O(n²) peor caso.
# Se usa el pivote "mediana de tres" para evitar el peor caso con datos ya ordenados.

def quick_sort(lista, cmp):
    datos = list(lista)
    _quick(datos, 0, len(datos) - 1, cmp)
    return datos


def _quick(a, bajo, alto, cmp):
    while bajo < alto:
        p = _particion(a, bajo, alto, cmp)
        # recursión sobre la parte más pequeña (limita la profundidad de la pila)
        if p - bajo < alto - p:
            _quick(a, bajo, p - 1, cmp)
            bajo = p + 1
        else:
            _quick(a, p + 1, alto, cmp)
            alto = p - 1


def _particion(a, bajo, alto, cmp):
    medio = (bajo + alto) // 2
    # mediana de tres: deja la mediana de (bajo, medio, alto) en la posición alto
    if cmp(a[medio], a[bajo]) < 0:
        a[medio], a[bajo] = a[bajo], a[medio]
    if cmp(a[alto], a[bajo]) < 0:
        a[alto], a[bajo] = a[bajo], a[alto]
    if cmp(a[medio], a[alto]) < 0:
        a[medio], a[alto] = a[alto], a[medio]
    pivote = a[alto]
    i = bajo - 1
    for j in range(bajo, alto):
        if cmp(a[j], pivote) <= 0:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[alto] = a[alto], a[i + 1]
    return i + 1


# ----------------------------- HEAP SORT ------------------------------------
# Construye un montículo de máximos y extrae el mayor en cada paso.
# O(n log n) en todos los casos. In-place (memoria O(1)). No es estable.

def heap_sort(lista, cmp):
    a = list(lista)
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):      # construir el montículo
        _hundir(a, n, i, cmp)
    for fin in range(n - 1, 0, -1):         # extraer el máximo y reducir el montículo
        a[0], a[fin] = a[fin], a[0]
        _hundir(a, fin, 0, cmp)
    return a


def _hundir(a, n, i, cmp):
    while True:
        mayor = i
        izq, der = 2 * i + 1, 2 * i + 2
        if izq < n and cmp(a[izq], a[mayor]) > 0:
            mayor = izq
        if der < n and cmp(a[der], a[mayor]) > 0:
            mayor = der
        if mayor == i:
            return
        a[i], a[mayor] = a[mayor], a[i]
        i = mayor


ALGORITMOS = {
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort,
}


def esta_ordenada(lista, cmp):
    """Verifica que la lista respete el criterio de comparación."""
    return all(cmp(lista[i], lista[i + 1]) <= 0 for i in range(len(lista) - 1))
