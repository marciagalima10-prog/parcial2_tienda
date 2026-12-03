"""
graficos.py
Gráficos de los tiempos de ejecución (requiere matplotlib).
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

COLORES = ["#2E6FA7", "#E08A2E", "#3C9A5F"]


def generar_graficos(r, carpeta="graficos"):
    os.makedirs(carpeta, exist_ok=True)
    plt.rcParams.update({"font.size": 12, "axes.spines.top": False, "axes.spines.right": False})

    # 1) Ordenamiento por criterio
    criterios = list(r["ordenamiento"])
    algoritmos = list(r["ordenamiento"][criterios[0]])
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ancho = 0.25
    for i, alg in enumerate(algoritmos):
        valores = [r["ordenamiento"][c][alg]["tiempo_us"] for c in criterios]
        xs = [x + (i - 1) * ancho for x in range(len(criterios))]
        barras = ax.bar(xs, valores, ancho, label=alg, color=COLORES[i])
        ax.bar_label(barras, fmt="%.1f", padding=2, fontsize=10)
    ax.set_xticks(range(len(criterios)), criterios)
    ax.set_ylabel("Tiempo promedio (µs)")
    ax.set_title("Ordenamiento de 50 productos")
    ax.set_ylim(0, ax.get_ylim()[1] * 1.22)
    ax.legend(frameon=False, loc="upper center", ncol=3)
    fig.tight_layout()
    fig.savefig(f"{carpeta}/ordenamiento.png", dpi=200)
    plt.close(fig)

    # 2) Números vs objetos
    fig, ax = plt.subplots(figsize=(8, 4.5))
    nv = r["numeros_vs_objetos"]
    for j, (clave, etiqueta) in enumerate([("numeros_us", "Números simples"), ("objetos_us", "Objetos Producto")]):
        valores = [nv[a][clave] for a in algoritmos]
        xs = [x + (j - 0.5) * 0.35 for x in range(len(algoritmos))]
        barras = ax.bar(xs, valores, 0.35, label=etiqueta, color=COLORES[j])
        ax.bar_label(barras, fmt="%.1f", padding=2, fontsize=10)
    ax.set_xticks(range(len(algoritmos)), algoritmos)
    ax.set_ylabel("Tiempo promedio (µs)")
    ax.set_title("Ordenar 50 precios: números vs. objetos")
    ax.set_ylim(0, ax.get_ylim()[1] * 1.22)
    ax.legend(frameon=False, loc="upper center", ncol=3)
    fig.tight_layout()
    fig.savefig(f"{carpeta}/numeros_vs_objetos.png", dpi=200)
    plt.close(fig)

    # 3) Búsquedas
    b = r["busqueda"]
    etiquetas = ["Binaria por id", "Lineal por id", "Lineal por nombre"]
    existen = [b["binaria_existen_us"], b["lineal_id_existen_us"], b["nombre_con_us"]]
    no_existen = [b["binaria_no_existen_us"], b["lineal_id_no_existen_us"], b["nombre_sin_us"]]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for j, (vals, etq) in enumerate([(existen, "Existen / con resultados"), (no_existen, "No existen / sin resultados")]):
        xs = [x + (j - 0.5) * 0.35 for x in range(3)]
        barras = ax.bar(xs, vals, 0.35, label=etq, color=COLORES[j])
        ax.bar_label(barras, fmt="%.1f", padding=2, fontsize=10)
    ax.set_xticks(range(3), etiquetas)
    ax.set_ylabel("Tiempo total de 10 búsquedas (µs)")
    ax.set_title("Búsqueda de productos")
    ax.set_ylim(0, ax.get_ylim()[1] * 1.22)
    ax.legend(frameon=False, loc="upper center", ncol=3)
    fig.tight_layout()
    fig.savefig(f"{carpeta}/busqueda.png", dpi=200)
    plt.close(fig)
