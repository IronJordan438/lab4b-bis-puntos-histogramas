# practica_puntos_histogramas.R — Práctica guiada 4b-bis (R)
# Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_puntos_histogramas.R
#
# Requiere: ggplot2, dplyr.

library(ggplot2)
library(dplyr)

AZUL <- "#205080"
ORO <- "#8a6d1f"

guardar <- function(p, nombre, width = 7, height = 4.2) {
  ggsave(file.path("figuras", paste0(nombre, ".png")), p,
         width = width, height = height, dpi = 150, bg = "white")
}

# TODO 0: crea la carpeta figuras/ si no existe.
dir.create("figuras", showWarnings = FALSE)

# ---------------------------------------------------------------------------
# TODO 1: carga data/ventas_express.csv en `ventas` e inspecciona la estructura
# ---------------------------------------------------------------------------
ventas <- read.csv("data/ventas_express.csv", stringsAsFactors = FALSE)
cat("============= Estructura y primeras filas =============\n")
str(ventas)
print(head(ventas))
cat("Faltantes por columna:\n")
print(colSums(is.na(ventas)))

# ---------------------------------------------------------------------------
# TODO 2: tablas resumen por tienda y por tipo_dia
#         Columnas: n, media, mediana, desv, minimo, maximo.
#         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
# ---------------------------------------------------------------------------
resumen_tienda <- ventas |>
  group_by(tienda) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  ) |>
  arrange(desc(mediana))

resumen_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  ) |>
  arrange(desc(mediana))

cat("\n============= Resumen por tienda =============\n")
print(resumen_tienda)
cat("\n============= Resumen por tipo de día =============\n")
print(resumen_tipo)

stopifnot(nrow(ventas) == 120)
stopifnot(all(resumen_tienda$n == 30))
stopifnot(sum(ventas$tipo_dia == "Laborable") == 80)
stopifnot(sum(ventas$tipo_dia == "Fin de semana") == 40)

# ---------------------------------------------------------------------------
# TODO 3: ordena las tiendas por mediana descendente y conviértelas en factor.
#         Convierte tipo_dia en factor con niveles c("Laborable", "Fin de semana").
# ---------------------------------------------------------------------------
ventas <- ventas |>
  mutate(
    tienda = factor(tienda, levels = resumen_tienda$tienda),
    tipo_dia = factor(tipo_dia, levels = c("Laborable", "Fin de semana"))
  )

# Semilla reproducible para geom_jitter
set.seed(7)

# ---------------------------------------------------------------------------
# TODO 4: gráfico de puntos por tienda
# ---------------------------------------------------------------------------
p_puntos_tienda <- ggplot(ventas, aes(x = tienda, y = ventas)) +
  geom_jitter(width = 0.16, height = 0, alpha = 0.65, color = AZUL, size = 2.2) +
  stat_summary(
    fun = median, fun.min = median, fun.max = median,
    geom = "errorbar", width = 0.5, color = ORO, linewidth = 1
  ) +
  labs(
    title = "Ventas diarias por tienda — Piloto Express (30 días)",
    subtitle = "Línea dorada: mediana de cada tienda",
    x = "Tienda",
    y = "Ventas diarias (USD)"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()

guardar(p_puntos_tienda, "puntos_ventas_tienda")

# ---------------------------------------------------------------------------
# TODO 5: los mismos puntos, coloreados por tipo_dia
# ---------------------------------------------------------------------------
p_puntos_tipo <- ggplot(ventas, aes(x = tienda, y = ventas, color = tipo_dia)) +
  geom_jitter(width = 0.16, height = 0, alpha = 0.7, size = 2.2) +
  scale_color_manual(values = c("Laborable" = AZUL, "Fin de semana" = ORO)) +
  labs(
    title = "Ventas diarias por tienda y tipo de día",
    x = "Tienda",
    y = "Ventas diarias (USD)",
    color = "Tipo de día"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()

guardar(p_puntos_tipo, "puntos_ventas_tipo_dia")

# ---------------------------------------------------------------------------
# TODO 6: histogramas de 10 y 40 intervalos
# ---------------------------------------------------------------------------
limites <- range(ventas$ventas)
ancho_bin <- function(b) (limites[2] - limites[1]) / b

for (b in c(10, 40)) {
  p_hist <- ggplot(ventas, aes(x = ventas)) +
    geom_histogram(
      binwidth = ancho_bin(b), boundary = limites[1],
      fill = AZUL, color = "white", alpha = 0.9
    ) +
    labs(
      title = paste0("Distribución de ventas diarias (", b, " intervalos)"),
      x = "Ventas diarias (USD)",
      y = "Días"
    ) +
    coord_cartesian(xlim = c(0, 4000)) +
    theme_minimal()

  guardar(p_hist, paste0("hist_bins", b))
}

# ---------------------------------------------------------------------------
# TODO 7: histograma elegido (20 intervalos) con media y mediana
# ---------------------------------------------------------------------------
media_global <- mean(ventas$ventas)
mediana_global <- median(ventas$ventas)

p_hist20 <- ggplot(ventas, aes(x = ventas)) +
  geom_histogram(
    binwidth = ancho_bin(20), boundary = limites[1],
    fill = AZUL, color = "white", alpha = 0.9
  ) +
  geom_vline(xintercept = media_global, color = ORO, linewidth = 1, linetype = "solid") +
  geom_vline(xintercept = mediana_global, color = "black", linewidth = 1, linetype = "dashed") +
  labs(
    title = "Distribución de ventas diarias (20 intervalos)",
    subtitle = sprintf(
      "Línea dorada sólida: media (%.1f USD) · Línea negra discontinua: mediana (%.1f USD)",
      media_global, mediana_global
    ),
    x = "Ventas diarias (USD)",
    y = "Días"
  ) +
  coord_cartesian(xlim = c(0, 4000)) +
  theme_minimal()

guardar(p_hist20, "hist_bins20")

# ---------------------------------------------------------------------------
# TODO 8: histograma por tipo de día (dos paneles)
# ---------------------------------------------------------------------------
medianas_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(mediana = median(ventas), .groups = "drop")

p_hist_tipo <- ggplot(ventas, aes(x = ventas, fill = tipo_dia)) +
  geom_histogram(
    binwidth = ancho_bin(20), boundary = limites[1],
    color = "white", alpha = 0.9, show.legend = FALSE
  ) +
  geom_vline(
    data = medianas_tipo, aes(xintercept = mediana),
    color = "black", linetype = "dashed", linewidth = 0.9
  ) +
  scale_fill_manual(values = c("Laborable" = AZUL, "Fin de semana" = ORO)) +
  facet_wrap(~ tipo_dia, ncol = 2) +
  labs(
    title = "Ventas diarias por tipo de día (20 intervalos)",
    subtitle = "Línea discontinua: mediana de cada grupo",
    x = "Ventas diarias (USD)",
    y = "Días"
  ) +
  coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)) +
  theme_minimal()

guardar(p_hist_tipo, "hist_por_tipo_dia", width = 9.2, height = 4)

# ---------------------------------------------------------------------------
# TODO 9: verificación final
# ---------------------------------------------------------------------------
cat("\n============= Conteos por bin (hist) =============\n")
for (b in c(10, 20, 40)) {
  cortes <- seq(limites[1], limites[2], length.out = b + 1)
  h <- hist(ventas$ventas, breaks = cortes, plot = FALSE)
  cat(sprintf("Bins %d: %s\n", b, paste(h$counts, collapse = ", ")))
}

ventas_ord <- ventas |> arrange(ventas)
cat("\n============= 3 valores más bajos =============\n")
print(head(ventas_ord[, c("fecha", "tienda", "tipo_dia", "ventas")], 3))
cat("\n============= 3 valores más altos =============\n")
print(tail(ventas_ord[, c("fecha", "tienda", "tipo_dia", "ventas")], 3))

archivos_png <- sort(list.files("figuras", pattern = "\\.png$"))
cat(sprintf("\nFiguras generadas (%d): %s\n", length(archivos_png), paste(archivos_png, collapse = ", ")))
stopifnot(length(archivos_png) >= 6)

cat("Listo: revisa los gráficos en figuras/\n")
