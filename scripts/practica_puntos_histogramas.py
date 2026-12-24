# pega aquí el código de la celda 2
# practica_puntos_histogramas.py — Práctica guiada 4b-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
#
# Requiere: pandas, numpy, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_express.csv en `ventas`
    #         Imprime shape, dtypes y las primeras filas.
    #         Pista: pd.read_csv("data/ventas_express.csv")
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_express.csv")
    print(ventas.shape)
    print(ventas.dtypes)
    print(ventas.head())

    # ------------------------------------------------------------------
    # TODO 2: tablas resumen por tienda y por tipo_dia
    #         Columnas: count, mean, median, std, min, max.
    #         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
    #         Pista: ventas.groupby("tienda")["ventas"].agg([...])
    # ------------------------------------------------------------------
    resumen_tienda = (
        ventas.groupby("tienda")["ventas"]
        .agg(["count", "mean", "median", "std", "min", "max"])
        .sort_values("median", ascending=False)
        .round(1)
    )
    resumen_tipo = (
        ventas.groupby("tipo_dia")["ventas"]
        .agg(["count", "mean", "median", "std", "min", "max"])
        .sort_values("median", ascending=False)
        .round(1)
    )
    print(resumen_tienda)
    print(resumen_tipo)
    print(ventas["ventas"].describe().round(1))

    # ------------------------------------------------------------------
    # TODO 3: gráfico de puntos por tienda
    #         - Ordena las tiendas por mediana descendente.
    #         - Un punto por observación: ax.scatter(x + jitter, ventas)
    #         - Jitter reproducible: rng = np.random.default_rng(7)
    #           jitter = rng.uniform(-0.16, 0.16, size=len(ventas))
    #         - Marca la mediana de cada tienda con un segmento dorado (ax.hlines).
    #         - Título, xlabel "Tienda", ylabel "Ventas diarias (USD)", ylim (0, 4000).
    #         - Leyenda con la mediana; guardar "puntos_ventas_tienda".
    # ------------------------------------------------------------------
    orden = resumen_tienda.index.tolist()
    posicion = {tienda: i for i, tienda in enumerate(orden)}
    x = ventas["tienda"].map(posicion).to_numpy(dtype=float)

    rng = np.random.default_rng(7)
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(
        x + jitter,
        ventas["ventas"],
        s=30,
        color="#00FDFF",
        alpha=0.65,
        edgecolor="white",
        linewidth=0.4,
    )
    for i, tienda in enumerate(orden):
        med = resumen_tienda.loc[tienda, "median"]
        ax.hlines(med, i - 0.25, i + 0.25, colors=ORO, linewidth=2.5)
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda - piloto express (30 días)")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.legend(handles=[Line2D([0], [0], color=ORO, lw=2.5, label="Mediana")], loc="upper right")
    guardar(fig, "puntos_ventas_tienda")

    # ------------------------------------------------------------------
    # TODO 4: los mismos puntos, coloreados por tipo_dia
    #         - Un color por tipo de día (AZUL laborable, ORO fin de semana).
    #         - Leyenda con el título "Tipo de día"; mismo orden de tiendas y mismo jitter.
    #         - Guardar "puntos_ventas_tipo_dia".
    # ------------------------------------------------------------------
    mapa_colores = {"Laborable": "#6771C7", "Fin de semana": "#3FDE2F"}
    colores = ventas["tipo_dia"].map(mapa_colores)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(
        x + jitter,
        ventas["ventas"],
        s=30,
        c=colores,
        alpha=0.65,
        edgecolor="white",
        linewidth=0.4,
    )
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda y tipo de día")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    leyenda_tipo = [
        Line2D([0], [0], marker="o", color="w", label="Laborable", markerfacecolor="#6771C7", markersize=8),
        Line2D([0], [0], marker="o", color="w", label="Fin de semana", markerfacecolor="#3FDE2F", markersize=8),
    ]
    ax.legend(handles=leyenda_tipo, title="Tipo de día", loc="upper right")
    guardar(fig, "puntos_ventas_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 5: histogramas de 10 y 40 intervalos
    #         - Mismos límites en los dos: range=(ventas.min(), ventas.max()).
    #         - Título, xlabel "Ventas diarias (USD)", ylabel "Días", xlim (0, 4000).
    #         - Guardar "hist_bins10" y "hist_bins40".
    # ------------------------------------------------------------------
    valores = ventas["ventas"]
    limites = (valores.min(), valores.max())

    for bins in (10, 40):
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.hist(valores, bins=bins, range=limites, color="#6771C7", edgecolor="white")
        ax.set_title(f"Distribución de ventas diarias ({bins} intervalos)")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_ylabel("Días")
        ax.set_xlim(0, 4000)
        guardar(fig, f"hist_bins{bins}")

    # ------------------------------------------------------------------
    # TODO 6: histograma elegido (20 intervalos) con media y mediana
    #         - ax.axvline para la media (línea sólida) y la mediana (discontinua).
    #         - Leyenda con los valores redondeados.
    #         - Guardar "hist_bins20".
    # ------------------------------------------------------------------
    media = valores.mean()
    mediana = valores.median()

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(valores, bins=20, range=limites, color="#6771C7", edgecolor="white")
    ax.axvline(media, color=ORO, linestyle="-", linewidth=2, label=f"Media: {media:.1f}")
    ax.axvline(mediana, color="#E63946", linestyle="--", linewidth=2, label=f"Mediana: {mediana:.1f}")
    ax.set_title("Distribución de ventas diarias (20 intervalos)")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.set_ylabel("Días")
    ax.set_xlim(0, 4000)
    ax.legend()
    guardar(fig, "hist_bins20")

    # ------------------------------------------------------------------
    # TODO 7: histograma por tipo de día (dos paneles)
    #         - fig, axes = plt.subplots(1, 2, sharex=True, sharey=True)
    #         - Mismos bins (20) y el mismo range en los dos paneles.
    #         - Una línea vertical con la mediana de cada grupo.
    #         - Guardar "hist_por_tipo_dia".
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4), sharex=True, sharey=True)
    for ax, tipo, color_bar in zip(axes, ["Laborable", "Fin de semana"], ["#6771C7", "#3FDE2F"]):
        subset = ventas.loc[ventas["tipo_dia"] == tipo, "ventas"]
        med_tipo = subset.median()
        ax.hist(subset, bins=20, range=limites, color=color_bar, edgecolor="white")
        ax.axvline(med_tipo, color="black", linestyle="--", linewidth=1.8, label=f"Mediana: {med_tipo:.1f}")
        ax.set_title(tipo)
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_xlim(0, 4000)
        ax.legend()
    axes[0].set_ylabel("Días")
    fig.suptitle("Distribución de ventas diarias por tipo de día", y=1.02)
    guardar(fig, "hist_por_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 8: verificación final
    #         - Imprime los conteos por bin para 10, 20 y 40
    #           (np.histogram con el mismo range).
    #         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
    #         - Confirma que hay 6 gráficos en figuras/.
    # ------------------------------------------------------------------
    for b in (10, 20, 40):
        conteos, _ = np.histogram(valores, bins=b, range=limites)
        print(f"Bins={b}: {conteos}")
    print(ventas.nsmallest(3, "ventas")[["fecha", "tienda", "tipo_dia", "ventas"]])
    print(ventas.nlargest(3, "ventas")[["fecha", "tienda", "tipo_dia", "ventas"]])
    archivos = sorted(p.name for p in SALIDA.glob("*.png"))
    print(f"Figuras ({len(archivos)}):", archivos)

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
