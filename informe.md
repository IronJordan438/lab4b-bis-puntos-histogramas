# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 22/12/2026

## Resumen ejecutivo
Las ventas del piloto Express (120 registros) presentan una dispersión marcada (media global de 1868.3 USD, mediana de 1731.5 USD y desviación estándar de 525.9 USD). Donde los fines de semana superan a los días laborables (medianas de 2470.5 USD vs. 1573.5 USD), lo que explica gran parte de la forma bimodal de la distribución agregada. Se identificaron valores extremos relevantes —destacando un mínimo atípico de 320 USD en El Batán (domingo 15/11/2026) y un máximo de 3781 USD en Samborondón (sábado 21/11/2026)— que deben auditarse antes de tomar decisiones de escalamiento.

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 |
| Tiendas | 4 (Samborondón, Cumbayá, El Inca, El Batán) |
| Días por tienda | 30 |
| Días laborables | 80 |
| Días de fin de semana | 40 |
| Valores faltantes | 0 |

*Verifica en voz alta: 4 tiendas × 30 días = 120; 80 laborables + 40 de fin de semana = 120. Escribe 1–2 líneas: ¿qué permite comparar que todas las tiendas tengan la misma cobertura?*

El conjunto de datos está balanceado: 4 tiendas × 30 días = 120 registros, y 80 días laborables + 40 días de fin de semana = 120. Esta cobertura idéntica evita sesgos de muestreo al comparar medianas y dispersión entre tiendas.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Samborondón | 30 | 2115.3 | 1858.0 | 547.5 | 1566 | 3781 |
| Cumbayá | 30 | 1999.3 | 1780.0 | 456.5 | 1445 | 2738 |
| El Inca | 30 | 1789.0 | 1589.5 | 440.4 | 1274 | 2558 |
| El Batán | 30 | 1569.7 | 1482.0 | 503.4 | 320 | 2472 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Laborable | 80 | 1583.1 | 1573.5 | 242.7 | 1025 | 2534 |
| Fin de semana | 40 | 2438.8 | 2470.5 | 473.3 | 320 | 3781 |
| **Todos** | **120** | **1868.3** | **1731.5** | **525.9** | **320** | **3781** |

*Escribe 2–3 líneas: ¿qué tienda tiene la mediana más alta? ¿Cuánto se separan las medianas de laborable y fin de semana? ¿Qué medida es más estable frente a los días atípicos: media o mediana?*

La mediana más alta corresponde a **Samborondón** (1858.0 USD). La separación entre las medianas de fin de semana y día laborable es de **897.0 USD** (2470.5 − 1573.5). En este piloto, la **mediana** es la medida de tendencia central más confiable porque no se deja arrastrar por días extremos como los 320 USD de El Batán o los 3781 USD de Samborondón.

## 3. Gráfico de puntos

*Incluye los dos gráficos: puntos por tienda (con la mediana marcada) y puntos coloreados por tipo de día. Para cada uno, 2–3 líneas: qué se ve de un vistazo, dónde se concentran los puntos y qué valores se separan del resto.*

**Reglas que debes aplicar:** un punto por observación · jitter reproducible · transparencia · tiendas ordenadas por mediana · título que diga qué se muestra · ejes con unidades.

* **Puntos por tienda (`figuras/puntos_ventas_tienda.png`):** Ordenar las tiendas por mediana revela un escalonamiento claro (Samborondón > Cumbayá > El Inca > El Batán), pero con fuerte traslape entre locales. Además, el gráfico deja a la vista los dos extremos aislados (320 USD en El Batán y 3781 USD en Samborondón) que en una simple tabla de promedios pasarían desapercibidos.

<img width="1034" height="581" alt="puntos_ventas_tienda" src="https://github.com/user-attachments/assets/40473b23-3016-4342-b5d2-9962b74afc27" />

* **Puntos por tipo de día (`figuras/puntos_ventas_tipo_dia.png`):** Al colorear por tipo de día, se observa que dentro de *cada* tienda los puntos se separan en dos nubes distintas: los días laborables se concentran en la franja media-baja y los fines de semana se desplazan hacia arriba.

<img width="1034" height="581" alt="puntos_ventas_tipo_dia" src="https://github.com/user-attachments/assets/b3ca791d-4550-4e39-bd21-04d2b910c0bb" />


## 4. Histogramas y elección de intervalos

*Incluye los tres histogramas (10, 20 y 40 bins) con los mismos límites. Completa la comparación:*

| Bins | Conteos (`np.histogram`, rango 320–3781) | Lectura | Problema |
| ---: | --- | --- | --- |
| 10 | `[1, 0, 16, 42, 23, 11, 25, 0, 1, 1]` | Panorama muy agregado | Oculta el valle claro entre los dos grupos principales |
| 20 | `[1, 0, 0, 0, 4, 12, 16, 26, 13, 10, 4, 7, 15, 10, 0, 0, 0, 1, 0, 1]` | Balance óptimo entre detalle y lectura global | Algunos bins vacíos en los extremos (esperables por los atípicos) |
| 40 | `[1, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 9, 1, 15, 13, 13, 9, 4, 8, 2, 2, 2, 3, 4, 9, 6, 5, 5, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]` | Alta resolución | Demasiado ruido y muchos bins con conteos muy bajos (0–2 días) |

**Bins elegidos:** 20 · **Justificación con conteos:** `[1, 0, 0, 0, 4, 12, 16, 26, 13, 10, 4, 7, 15, 10, 0, 0, 0, 1, 0, 1]`.

*Escribe 2–3 líneas: ¿dónde está la media y dónde la mediana? ¿Por qué se separan?*

Con 20 intervalos se distinguen con nitidez los dos modos de la distribución (el pico alrededor de los 1500–1700 USD y el segundo pico en torno a los 2400–2700 USD) junto con la separación de los valores extremos, sin fragmentar los 120 datos en ruido visual.

La media global (1868.3 USD) se ubica 136.8 USD por encima de la mediana (1731.5 USD), reflejando una **asimetría positiva** impulsada por la cola derecha de fines de semana (hasta 3781 USD).

<img width="1034" height="581" alt="hist_bins10" src="https://github.com/user-attachments/assets/606b2658-f973-4724-9724-d45e8cfd1db9" />

<img width="1034" height="581" alt="hist_bins20" src="https://github.com/user-attachments/assets/b4833d61-527d-4fb1-8622-7ae0344b5763" />

<img width="1034" height="581" alt="hist_bins40" src="https://github.com/user-attachments/assets/453ea23d-b09d-49d4-83e5-54bb1a07fe16" />

## 5. Histograma por tipo de día
*Incluye el gráfico de dos paneles (mismos bins y misma escala). Responde en 3–4 líneas: ¿qué forma tiene cada grupo por separado? ¿La forma bimodal del histograma general es una propiedad de los días o el resultado de mezclar dos grupos?*

Al desagregar el histograma de 20 intervalos en dos paneles (`figuras/hist_por_tipo_dia.png`), la aparente bimodalidad global desaparece: cada subgrupo es esencialmente unimodal y más simétrico. Los días laborables se agrupan estrechamente en torno a su mediana (1573.5 USD, desv. est. 242.7 USD), mientras que los fines de semana se centran mucho más alto (2470.5 USD, desv. est. 473.3 USD). Esto demuestra que la forma de doble pico del gráfico agregado era el resultado de mezclar dos regímenes operativos distintos.

<img width="1784" height="593" alt="hist_por_tipo_dia" src="https://github.com/user-attachments/assets/2aebe2d7-1647-4269-a990-0abdee2daaa2" />

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
| --- | --- | --- | --- | ---: | --- |
| 2026-11-15 | Domingo | El Batán | Fin de semana | 320 | Posible cierre parcial, incidente operativo, corte de energía o error de registro |
| 2026-11-19 | Jueves | El Batán | Laborable | 1025 | Día de baja afluencia o falta puntual de inventario |
| 2026-11-09 | Lunes | El Batán | Laborable | 1085 | Inicio de semana lento o efecto climático local |
| 2026-11-14 | Sábado | Cumbayá | Fin de semana | 2738 | Alto tráfico normal de fin de semana en zona comercial |
| 2026-11-01 | Domingo | Samborondón | Fin de semana | 3377 | Feriado/inicio de mes con alta afluencia |
| 2026-11-21 | Sábado | Samborondón | Fin de semana | 3781 | Promoción fuerte, evento local o pico de quincena |

*Incluye al menos el mínimo, el máximo y el laborable más alto. Verifica la fecha en el calendario del período (24/10–22/11/2026). Para cada valor extremo, propone una causa operativa (cierre, promoción, aniversario, error de registro). Explica por qué un valor puede parecer normal en el total y ser atípico dentro de su grupo.*

Un valor puede parecer "normal" dentro del histograma global (por ejemplo, un día laborable de 2534 USD, que cae cerca de la media de fin de semana) y, sin embargo, resultar atípico dentro de su propio grupo porque supera ampliamente la dispersión habitual de los días laborables (mediana de 1573.5 USD).

## 7. Interpretación para gerencia

*Responde en 3–4 líneas: ¿cómo se distribuyen las ventas diarias del piloto, qué días se salen del patrón y qué debería hacer gerencia con esta información antes de escalar el formato?*

Los datos confirman que el piloto Express opera con dos dinámicas muy diferentes: un piso estable en días laborables y una demanda significativamente mayor los fines de semana (+897.0 USD en mediana).Esto confirma que la planificación de personal, inventario y metas no debe basarse en el promedio global de 1868.3 USD, sino diferenciarse por tipo de día y por tienda. Antes de escalar el formato, se recomienda auditar el incidente de El Batán (15/11/2026, 320 USD) y replicar las prácticas comerciales que impulsaron los picos de Samborondón.

## Checklist antes de entregar

- [x] Las verificaciones cierran en 120, 30 por tienda y 80/40 por tipo.
- [x] La tabla resumen tiene n, media, mediana, desviación, mínimo y máximo.
- [x] Los puntos muestran **una observación por día**, no promedios.
- [x] El jitter es pequeño y no inventa categorías.
- [x] Los tres histogramas usan los mismos límites.
- [x] Los bins elegidos están justificados con los conteos.
- [x] El histograma por tipo de día usa los mismos bins y escala en ambos paneles.
- [x] Hay tres días atípicos con fecha y explicación plausible.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio y guarda los gráficos en `figuras/`.
