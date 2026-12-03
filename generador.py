"""
generador.py
Generación de datos de prueba: lista de productos aleatorios pero coherentes.
"""
import random
from producto import Producto

# Para cada categoría: tipos de producto y rango de precio realista (mínimo, máximo)
CATALOGO = {
    "Electrónica": (["Audífonos", "Teclado", "Mouse", "Monitor", "Tablet", "Smartwatch",
                     "Parlante Bluetooth", "Cargador", "Cámara Web", "Laptop"], (9.99, 1299.99)),
    "Ropa":        (["Camisa", "Pantalón", "Chaqueta", "Vestido", "Gorra", "Zapatillas",
                     "Sudadera", "Falda", "Medias", "Bufanda"], (4.99, 149.99)),
    "Libros":      (["Novela", "Libro de Cocina", "Diccionario", "Cómic", "Biografía",
                     "Libro de Python", "Atlas", "Guía de Viaje", "Poemario", "Enciclopedia"], (5.99, 89.99)),
    "Hogar":       (["Lámpara", "Cafetera", "Sartén", "Juego de Sábanas", "Cojín", "Reloj de Pared",
                     "Licuadora", "Toalla", "Florero", "Organizador"], (3.99, 249.99)),
    "Deportes":    (["Balón", "Raqueta", "Pesas", "Bicicleta", "Mat de Yoga", "Guantes",
                     "Botella Térmica", "Casco", "Cuerda para Saltar", "Mochila Deportiva"], (6.99, 599.99)),
    "Juguetes":    (["Rompecabezas", "Muñeca", "Carro a Control", "Bloques", "Peluche",
                     "Juego de Mesa", "Pelota Saltarina", "Kit de Ciencia", "Dron", "Yo-yo"], (2.99, 179.99)),
}

DESCRIPTORES = ["de Algodón", "Inalámbrico", "Premium", "Clásico", "Deluxe", "Pro", "Básico",
                "Ecológico", "Edición Especial", "Compacto", "Ultra", "Familiar", "Mini", "XL"]
MARCAS = ["Nova", "Andes", "Pacífico", "Vértice", "Cóndor", "Brisa", "Atlas", "Zenit"]


def generar_productos(cantidad=50, semilla=None):
    """Genera una lista de `cantidad` productos con id secuencial y único.

    Args:
        cantidad (int): número de productos a generar.
        semilla (int | None): semilla aleatoria para poder repetir el experimento.
    Returns:
        list[Producto]: productos en orden ALEATORIO (los id se barajan) para que
        ordenar por id también tenga sentido.
    """
    rnd = random.Random(semilla)
    productos = []
    nombres_usados = set()
    for i in range(1, cantidad + 1):
        categoria = rnd.choice(list(CATALOGO))
        tipos, (pmin, pmax) = CATALOGO[categoria]
        # Nombre variado y sin repetir: tipo + descriptor + marca
        while True:
            nombre = f"{rnd.choice(tipos)} {rnd.choice(DESCRIPTORES)} {rnd.choice(MARCAS)}"
            if nombre not in nombres_usados:
                nombres_usados.add(nombre)
                break
        precio = round(rnd.uniform(pmin, pmax), 2)
        stock = rnd.randint(0, 300)
        calificacion = round(rnd.uniform(1.0, 5.0), 1)
        productos.append(Producto(i, nombre, precio, categoria, stock, calificacion))
    rnd.shuffle(productos)          # el catálogo llega desordenado
    return productos


if __name__ == "__main__":
    for p in generar_productos(50, semilla=2026):
        print(p.fila())
