"""
main.py
Parcial 2 - Rendimiento con Algoritmos de Ordenamiento y Búsqueda en Datos Reales.
Escenario: catálogo de productos de una tienda en línea.

Ejecutar:  python main.py
Genera las tablas en consola, el archivo resultados.json y los gráficos en /graficos.
"""
import json
import os
import random
import time

from producto import por_precio_asc, por_calificacion_desc, por_id_asc, numeros_asc
from generador import generar_productos
from ordenamiento import ALGORITMOS, esta_ordenada, merge_sort
from busqueda import busqueda_binaria_por_id, busqueda_lineal_por_nombre

SEMILLA = 2026          # misma semilla = mismos datos en cada ejecución
CANTIDAD = 50
REPETICIONES = 1000     # ejecuciones por ronda de medición (50 datos se ordenan muy rápido)


def medir(funcion, repeticiones=REPETICIONES, rondas=5):
    """Devuelve el tiempo promedio de UNA ejecución de `funcion`, en microsegundos (µs).

    Como 50 datos se procesan en microsegundos, una sola medición tiene mucho "ruido".
    Por eso se ejecuta `repeticiones` veces por ronda, se calcula el promedio, y se
    toma la mejor de varias rondas (la menos afectada por otros procesos del sistema).
    """
    funcion()                                   # calentamiento
    mejores = []
    for _ in range(rondas):
        inicio = time.perf_counter()
        for _ in range(repeticiones):
            funcion()
        mejores.append((time.perf_counter() - inicio) / repeticiones * 1_000_000)
    return min(mejores)


def contar_comparaciones(algoritmo, datos, cmp):
    """Cuenta cuántas veces el algoritmo llama a la función de comparación."""
    contador = [0]

    def cmp_contado(a, b):
        contador[0] += 1
        return cmp(a, b)

    algoritmo(datos, cmp_contado)
    return contador[0]


def titulo(texto):
    print("\n" + "=" * 78)
    print(texto)
    print("=" * 78)


def main():
    resultados = {}
    productos = generar_productos(CANTIDAD, semilla=SEMILLA)

    # ------------------------------------------------------------------ PARTE 1
    titulo(f"PARTE 1: CATÁLOGO GENERADO ({len(productos)} productos, orden original)")
    print(f"{'ID':>4}  {'Nombre':<34}{'Categoría':<13}{'Precio':>10}{'Stock':>7}{'Calif.':>8}")
    for p in productos:
        print(p.fila())
    assert len({p.id for p in productos}) == CANTIDAD, "Los id deben ser únicos"

    # ------------------------------------------------------------------ PARTE 2
    criterios = {
        "Precio (ascendente)": por_precio_asc,
        "Calificación (descendente)": por_calificacion_desc,
    }
    numeros = [p.precio for p in productos]      # mismos valores, pero como números simples

    titulo(f"PARTE 2: ORDENAMIENTO (tiempo promedio por ordenamiento, en µs)")
    tabla_orden = {}
    for nombre_criterio, cmp in criterios.items():
        tabla_orden[nombre_criterio] = {}
        print(f"\nCriterio: {nombre_criterio}")
        print(f"  {'Algoritmo':<12}{'Tiempo (µs)':>14}{'Comparaciones':>16}{'Correcto':>10}")
        for nombre_alg, alg in ALGORITMOS.items():
            ordenada = alg(productos, cmp)
            ok = esta_ordenada(ordenada, cmp) and len(ordenada) == CANTIDAD
            t = medir(lambda: alg(productos, cmp))
            comps = contar_comparaciones(alg, productos, cmp)
            tabla_orden[nombre_criterio][nombre_alg] = {"tiempo_us": round(t, 2), "comparaciones": comps}
            print(f"  {nombre_alg:<12}{t:>14.2f}{comps:>16}{'Sí' if ok else 'NO':>10}")
        mejor = min(tabla_orden[nombre_criterio], key=lambda k: tabla_orden[nombre_criterio][k]["tiempo_us"])
        print(f"  -> Más eficiente: {mejor}")
        muestra = merge_sort(productos, cmp)[:5]
        print("  Primeros 5:")
        for p in muestra:
            print("   ", p.fila())

    print(f"\nComparación: mismos {CANTIDAD} precios como NÚMEROS SIMPLES (float)")
    print(f"  {'Algoritmo':<12}{'Números (µs)':>14}{'Objetos (µs)':>14}{'Diferencia':>12}")
    tabla_numeros = {}
    for nombre_alg, alg in ALGORITMOS.items():
        t_num = medir(lambda: alg(numeros, numeros_asc))
        t_obj = tabla_orden["Precio (ascendente)"][nombre_alg]["tiempo_us"]
        tabla_numeros[nombre_alg] = {"numeros_us": round(t_num, 2), "objetos_us": t_obj,
                                     "diferencia_pct": round((t_obj / t_num - 1) * 100, 1)}
        print(f"  {nombre_alg:<12}{t_num:>14.2f}{t_obj:>14.2f}{(t_obj / t_num - 1) * 100:>11.1f}%")

    resultados["ordenamiento"] = tabla_orden
    resultados["numeros_vs_objetos"] = tabla_numeros

    # ------------------------------------------------------------------ PARTE 3
    titulo("PARTE 3: BÚSQUEDA")
    por_id = merge_sort(productos, por_id_asc)       # la búsqueda binaria EXIGE orden por id
    assert esta_ordenada(por_id, por_id_asc)

    rnd = random.Random(SEMILLA)
    ids_existen = rnd.sample(range(1, CANTIDAD + 1), 10)
    ids_no_existen = rnd.sample(range(CANTIDAD + 1, 1000), 10)

    print("\n3.1 Búsqueda Binaria por id (arreglo ordenado por id)")
    print(f"  {'id':>5}{'¿Existe?':>10}{'Comparaciones':>15}  Producto")
    comps_bin = []
    for id_b in ids_existen + ids_no_existen:
        prod, c = busqueda_binaria_por_id(por_id, id_b)
        comps_bin.append(c)
        print(f"  {id_b:>5}{'Sí' if prod else 'No':>10}{c:>15}  {prod.nombre if prod else '-'}")

    t_bin_exist = medir(lambda: [busqueda_binaria_por_id(por_id, i) for i in ids_existen])
    t_bin_noexist = medir(lambda: [busqueda_binaria_por_id(por_id, i) for i in ids_no_existen])

    # Referencia: buscar los mismos id de forma lineal (sin aprovechar el orden)
    def lineal_id(lista, id_b):
        for p in lista:
            if p.id == id_b:
                return p
        return None
    t_lin_exist = medir(lambda: [lineal_id(productos, i) for i in ids_existen])
    t_lin_noexist = medir(lambda: [lineal_id(productos, i) for i in ids_no_existen])

    print(f"\n  Tiempo total 10 búsquedas que EXISTEN:    {t_bin_exist:8.2f} µs  (lineal: {t_lin_exist:.2f} µs)")
    print(f"  Tiempo total 10 búsquedas que NO EXISTEN: {t_bin_noexist:8.2f} µs  (lineal: {t_lin_noexist:.2f} µs)")
    print(f"  Comparaciones máximas binaria: {max(comps_bin)}  (log2(50) ≈ 5.6)")

    # 3.2 Búsqueda por nombre (subcadena)
    con_resultado = ["camisa", "pro", "nova", "lámpara", "premium", "libro", "mini", "cóndor", "balón", "xl"]
    sin_resultado = ["televisor", "xyz", "refrigeradora", "celular", "perfume",
                     "zapatos de cuero", "impresora", "sofá", "anillo", "tostadora"]
    # Se ajustan las listas a los nombres reales generados
    nombres = " | ".join(p.nombre.lower() for p in productos)
    con_resultado = [s for s in con_resultado if s in nombres]
    extras = [w.lower() for p in productos for w in p.nombre.split() if len(w) > 3]
    for w in extras:
        if len(con_resultado) == 10:
            break
        if w not in con_resultado:
            con_resultado.append(w)
    sin_resultado = [s for s in sin_resultado if s not in nombres][:10]

    print("\n3.2 Búsqueda Lineal por nombre (subcadena, sin distinguir mayúsculas)")
    print(f"  {'Subcadena':<20}{'Resultados':>11}  Ejemplo")
    for s in con_resultado + sin_resultado:
        r = busqueda_lineal_por_nombre(productos, s)
        print(f"  {s:<20}{len(r):>11}  {r[0].nombre if r else '-'}")
    t_nom_con = medir(lambda: [busqueda_lineal_por_nombre(productos, s) for s in con_resultado])
    t_nom_sin = medir(lambda: [busqueda_lineal_por_nombre(productos, s) for s in sin_resultado])
    print(f"\n  Tiempo total 10 búsquedas CON resultados: {t_nom_con:8.2f} µs")
    print(f"  Tiempo total 10 búsquedas SIN resultados: {t_nom_sin:8.2f} µs")

    resultados["busqueda"] = {
        "ids_existen": ids_existen, "ids_no_existen": ids_no_existen,
        "binaria_existen_us": round(t_bin_exist, 2), "binaria_no_existen_us": round(t_bin_noexist, 2),
        "lineal_id_existen_us": round(t_lin_exist, 2), "lineal_id_no_existen_us": round(t_lin_noexist, 2),
        "comparaciones_binaria_max": max(comps_bin),
        "comparaciones_binaria": comps_bin,
        "subcadenas_con": con_resultado, "subcadenas_sin": sin_resultado,
        "nombre_con_us": round(t_nom_con, 2), "nombre_sin_us": round(t_nom_sin, 2),
    }

    with open("resultados.json", "w", encoding="utf-8") as f:
        json.dump(resultados, f, ensure_ascii=False, indent=2)
    print("\nResultados guardados en resultados.json")

    try:
        from graficos import generar_graficos
        generar_graficos(resultados)
        print("Gráficos guardados en la carpeta graficos/")
    except ImportError:
        print("(Instale matplotlib para generar los gráficos: pip install matplotlib)")


if __name__ == "__main__":
    main()
