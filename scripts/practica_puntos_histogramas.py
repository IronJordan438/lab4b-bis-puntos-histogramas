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
RUTA_DATA = Path("data/ventas_express.csv")
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def cargar_y_verificar(ruta=RUTA_DATA):
    ventas = pd.read_csv(ruta)
    print("=============forma y tipos============")
    print(ventas.shape)
    print(ventas.dtypes)
    print("=====================primeras filas======================================")
    print(ventas.head())
    assert len(ventas) == 120, "Se esperaban 120 registros"
    assert (ventas.groupby("tienda").size() == 30).all(), "Cada tienda debe tener 30 días"
    tipos = ventas["tipo_dia"].value_counts()
    assert tipos.get("Laborable", 0) == 80 and tipos.get("Fin de semana", 0) == 40
    print("Faltantes:\n", ventas.isna().sum())
    return ventas


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_express.csv en `ventas`
    #         Imprime shape, dtypes y las primeras filas.
    #         Pista: pd.read_csv("data/ventas_express.csv")
    # ------------------------------------------------------------------
    ventas = cargar_y_verificar()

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

    print("=====================resumen por tienda======================================")
    print(resumen_tienda)
    print("=====================resumen por tipo de dia======================================")
    print(resumen_tipo)
    print("=====================GLOBAL======================================")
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
    orden = ventas.groupby("tienda")["ventas"].median().sort_values(ascending=False).index.tolist()
    posicion = {tienda: i for i, tienda in enumerate(orden)}
    print(posicion)
    x = ventas["tienda"].map(posicion).to_numpy(dtype=float)

    rng = np.random.default_rng(7)
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(
        x + jitter,
        ventas["ventas"],
        s=30,
        color="#3A4A94",
        alpha=0.65,
        edgecolor="white",
        linewidth=0.4,
    )
    medianas = ventas.groupby("tienda")["ventas"].median().reindex(orden)
    ax.hlines(
        medianas.to_numpy(),
        np.arange(len(orden)) - 0.25,
        np.arange(len(orden)) + 0.25,
        colors=ORO,
        linewidth=2.5,
    )
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda - piloto express (30 dias)")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.legend(handles=[Line2D([0], [0], color=ORO, lw=2.5, label="Mediana")])
    guardar(fig, "puntos_ventas_tienda")

    # ------------------------------------------------------------------
    # TODO 4: los mismos puntos, coloreados por tipo_dia
    #         - Un color por tipo de día (AZUL laborable, ORO fin de semana).
    #         - Leyenda con el título "Tipo de día"; mismo orden de tiendas y mismo jitter.
    #         - Guardar "puntos_ventas_tipo_dia".
    # ------------------------------------------------------------------
    colores = ventas["tipo_dia"].map({"Laborable": AZUL, "Fin de semana": ORO})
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
    ax.set_title("Ventas diarias por tienda y tipo de dia")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    handles_tipo = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor=AZUL, markersize=7, label="Laborable"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=ORO, markersize=7, label="Fin de semana"),
    ]
    ax.legend(handles=handles_tipo, title="Tipo de día")
    guardar(fig, "puntos_ventas_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 5: histogramas de 10 y 40 intervalos
    #         - Mismos límites en los dos: range=(ventas.min(), ventas.max()).
    #         - Título, xlabel "Ventas diarias (USD)", ylabel "Días", xlim (0, 4000).
    #         - Guardar "hist_bins10" y "hist_bins40".
    # ------------------------------------------------------------------
    # TODO 6: histograma elegido (20 intervalos) con media y mediana
    #         - ax.axvline para la media (línea sólida) y la mediana (discontinua).
    #         - Leyenda con los valores redondeados.
    #         - Guardar "hist_bins20".
    # ------------------------------------------------------------------
    valores = ventas["ventas"]
    limites = (valores.min(), valores.max())
    media, mediana = valores.mean(), valores.median()

    for bins in (8, 10, 20, 40):
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.hist(valores, bins=bins, range=limites, color="#254965", edgecolor="white")
        ax.axvline(media, color="#654798", linewidth=1.8, label=f"Media: {media:,.0f} USD")
        ax.axvline(
            mediana,
            color="#549632",
            linewidth=1.8,
            label=f"Mediana: {mediana:,.1f} USD",
            linestyle="--",
        )
        ax.set_title(f"Distribucion de ventas diarias ({bins} intervalos)")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_ylabel("Días")
        ax.legend(loc="upper right")
        ax.set_xlim(0, 4000)
        guardar(fig, f"hist_bins{bins}")

    # ------------------------------------------------------------------
    # TODO 7: histograma por tipo de día (dos paneles)
    #         - fig, axes = plt.subplots(1, 2, sharex=True, sharey=True)
    #         - Mismos bins (20) y el mismo range en los dos paneles.
    #         - Una línea vertical con la mediana de cada grupo.
    #         - Guardar "hist_por_tipo_dia".
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(12, 4), sharex=True, sharey=True)
    for ax, grupo, color in zip(axes, ["Laborable", "Fin de semana"], ["#674512", "#549632"]):
        datos = ventas.loc[ventas["tipo_dia"] == grupo, "ventas"]
        med_grupo = datos.median()
        ax.hist(datos, bins=20, range=limites, color=color, edgecolor="white")
        ax.axvline(med_grupo, color="black", linewidth=1.4, linestyle="--", label=f"Mediana: {med_grupo:.1f}")
        ax.set_title(f"{grupo} (n = {len(datos)})")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.legend()
    axes[0].set_ylabel("Días")
    axes[0].set_xlim(0, 4000)
    fig.suptitle("Ventas diarias por tipo de dia (20 intervalos)", fontsize=12)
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
        print(f"Bins {b}:", conteos.tolist())

    ordenado = ventas.sort_values("ventas")
    print("3 más bajos:\n", ordenado[["fecha", "tienda", "tipo_dia", "ventas"]].head(3))
    print("3 más altos:\n", ordenado[["fecha", "tienda", "tipo_dia", "ventas"]].tail(3))
    archivos = sorted(p.name for p in SALIDA.glob("*.png"))
    print("Figuras:", archivos)
    assert len(archivos) >= 6, f"Se esperaban al menos 6 gráficos, hay {len(archivos)}"

    print(f"Listo: revisa los gráficos en {SALIDA}/")
