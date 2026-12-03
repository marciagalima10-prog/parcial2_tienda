"""
producto.py
Modelo de datos: clase Producto de la tienda en línea.
"""


class Producto:
    """Representa un producto del catálogo de la tienda en línea.

    Atributos:
        id (int): identificador único, generado de forma secuencial.
        nombre (str): nombre del producto.
        precio (float): precio en dólares.
        categoria (str): categoría (Electrónica, Ropa, Libros, Hogar, ...).
        stock (int): unidades disponibles en inventario.
        calificacionPromedio (float): calificación de 1.0 a 5.0.
    """

    def __init__(self, id, nombre, precio, categoria, stock, calificacionPromedio):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.stock = stock
        self.calificacionPromedio = calificacionPromedio

    def __repr__(self):
        return (f"Producto(id={self.id}, nombre='{self.nombre}', precio={self.precio:.2f}, "
                f"categoria='{self.categoria}', stock={self.stock}, "
                f"calificacion={self.calificacionPromedio:.1f})")

    def fila(self):
        """Devuelve el producto formateado como fila de tabla para imprimir en consola."""
        return (f"{self.id:>4}  {self.nombre:<34}{self.categoria:<13}"
                f"${self.precio:>9.2f}{self.stock:>7}{self.calificacionPromedio:>8.1f}")


# ---------------------------------------------------------------------------
# Funciones de comparación (se pasan a los algoritmos de ordenamiento).
# Cada función recibe dos productos (a, b) y devuelve:
#   un número negativo si a debe ir ANTES que b,
#   0 si son equivalentes,
#   un número positivo si a debe ir DESPUÉS de b.
# ---------------------------------------------------------------------------

def por_precio_asc(a, b):
    """Precio ascendente: el más barato primero."""
    if a.precio < b.precio:
        return -1
    if a.precio > b.precio:
        return 1
    return 0


def por_calificacion_desc(a, b):
    """Calificación promedio descendente: el mejor calificado primero."""
    if a.calificacionPromedio > b.calificacionPromedio:
        return -1
    if a.calificacionPromedio < b.calificacionPromedio:
        return 1
    return 0


def por_id_asc(a, b):
    """Id ascendente (necesario para la búsqueda binaria)."""
    return a.id - b.id


def numeros_asc(a, b):
    """Comparación de números simples (para comparar contra objetos)."""
    if a < b:
        return -1
    if a > b:
        return 1
    return 0
