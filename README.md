# Parcial 2 — Rendimiento con Algoritmos de Ordenamiento y Búsqueda

Módulo de gestión de productos de una tienda en línea (Python 3).

## Archivos
| Archivo | Contenido |
|---|---|
| `producto.py` | Clase `Producto` y funciones de comparación (precio asc., calificación desc., id asc.) |
| `generador.py` | Generación de 50 productos aleatorios coherentes con id únicos |
| `ordenamiento.py` | Merge Sort, Quick Sort y Heap Sort genéricos (reciben una función de comparación) |
| `busqueda.py` | Búsqueda binaria por id y búsqueda lineal por subcadena del nombre |
| `main.py` | Ejecuta las 3 partes, mide tiempos y guarda `resultados.json` |
| `graficos.py` | Genera los gráficos en `graficos/` (requiere matplotlib) |

## Ejecutar
```
pip install matplotlib
python main.py
```
La salida completa de una ejecución está en `salida_consola.txt`.
