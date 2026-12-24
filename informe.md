# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** ___/___/2026

## Resumen ejecutivo

*Escribe 3–4 líneas: cómo se distribuyen las ventas del piloto, qué diferencia hay entre laborables y fines de semana y qué debería saber gerencia antes de escalar el formato.*

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | |
| Tiendas | |
| Días por tienda | |
| Días laborables | |
| Días de fin de semana | |
| Valores faltantes | |

*Verifica en voz alta: 4 tiendas × 30 días = 120; 80 laborables + 40 de fin de semana = 120. Escribe 1–2 líneas: ¿qué permite comparar que todas las tiendas tengan la misma cobertura?*

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| | | | | | | |
| | | | | | | |
| | | | | | | |
| | | | | | | |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | | | | | | |
| Fin de semana | | | | | | |
| **Todos** | | | | | | |

*Escribe 2–3 líneas: ¿qué tienda tiene la mediana más alta? ¿Cuánto se separan las medianas de laborable y fin de semana? ¿Qué medida es más estable frente a los días atípicos: media o mediana?*

## 3. Gráfico de puntos

*Incluye los dos gráficos: puntos por tienda (con la mediana marcada) y puntos coloreados por tipo de día. Para cada uno, 2–3 líneas: qué se ve de un vistazo, dónde se concentran los puntos y qué valores se separan del resto.*

**Reglas que debes aplicar:** un punto por observación · jitter reproducible · transparencia · tiendas ordenadas por mediana · título que diga qué se muestra · ejes con unidades.

## 4. Histogramas y elección de intervalos

*Incluye los tres histogramas (10, 20 y 40 bins) con los mismos límites. Completa la comparación:*

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | | |
| 20 | | |
| 40 | | |

**Bins elegidos:** ____ · **Justificación con conteos:** ______________________________________________.

*Escribe 2–3 líneas: ¿dónde está la media y dónde la mediana? ¿Por qué se separan?*

## 5. Histograma por tipo de día

*Incluye el gráfico de dos paneles (mismos bins y misma escala). Responde en 3–4 líneas: ¿qué forma tiene cada grupo por separado? ¿La forma bimodal del histograma general es una propiedad de los días o el resultado de mezclar dos grupos?*

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---:|---|
| | | | | | |
| | | | | | |
| | | | | | |

*Incluye al menos el mínimo, el máximo y el laborable más alto. Verifica la fecha en el calendario del período (24/10–22/11/2026). Para cada valor extremo, propone una causa operativa (cierre, promoción, aniversario, error de registro). Explica por qué un valor puede parecer normal en el total y ser atípico dentro de su grupo.*

## 7. Interpretación para gerencia

*Responde en 3–4 líneas: ¿cómo se distribuyen las ventas diarias del piloto, qué días se salen del patrón y qué debería hacer gerencia con esta información antes de escalar el formato?*

## Checklist antes de entregar

- [ ] Las verificaciones cierran en 120, 30 por tienda y 80/40 por tipo.
- [ ] La tabla resumen tiene n, media, mediana, desviación, mínimo y máximo.
- [ ] Los puntos muestran **una observación por día**, no promedios.
- [ ] El jitter es pequeño y no inventa categorías.
- [ ] Los tres histogramas usan los mismos límites.
- [ ] Los bins elegidos están justificados con los conteos.
- [ ] El histograma por tipo de día usa los mismos bins y escala en ambos paneles.
- [ ] Hay tres días atípicos con fecha y explicación plausible.
- [ ] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [ ] El código corre desde la raíz del repositorio y guarda los gráficos en `figuras/`.


# 

# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 23/12/2026

## Resumen ejecutivo

Las ventas diarias del piloto Express (120 registros en 4 tiendas) presentan una distribución global bimodal con media de 1,868.3 USD y mediana de 1,731.5 USD, influenciada por valores extremos entre 320 USD y 3,781 USD. Los fines de semana superan ampliamente a los días laborables en mediana (2,470.5 USD vs. 1,573.5 USD), lo que explica los dos picos del histograma general. Antes de escalar el formato, gerencia debe dimensionar operaciones e inventario por separado para cada tipo de día y auditar los eventos atípicos detectados.

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 |
| Tiendas | 4 (Samborondón, Cumbayá, El Inca, El Batán) |
| Días por tienda | 30 |
| Días laborables | 80 |
| Días de fin de semana | 40 |
| Valores faltantes | 0 *(confirmar con `ventas.isna().sum()`)* |

4 tiendas × 30 días = 120 registros; 80 días laborables + 40 días de fin de semana = 120. Que todas las tiendas tengan exactamente la misma cobertura temporal y la misma proporción de días laborables y de fin de semana permite comparar sus ventas de forma directa, sin sesgos por tamaño de muestra ni por calendario.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Samborondón | 30 | 2,115.3 | 1,858.0 | 547.5 | 1,566 | 3,781 |
| Cumbayá | 30 | 1,999.3 | 1,780.0 | 456.5 | 1,445 | 2,738 |
| El Inca | 30 | 1,789.0 | 1,589.5 | 440.4 | 1,274 | 2,558 |
| El Batán | 30 | 1,569.7 | 1,482.0 | 503.4 | 320 | 2,472 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | 80 | 1,583.1 | 1,573.5 | 242.7 | 1,025 | 2,534 |
| Fin de semana | 40 | 2,438.8 | 2,470.5 | 473.3 | 320 | 3,781 |
| **Todos** | 120 | 1,868.3 | 1,731.5 | 525.9 | 320 | 3,781 |

Samborondón tiene la mediana más alta (1,858.0 USD), superando en 376.0 USD a El Batán (1,482.0 USD). Las medianas de fin de semana (2,470.5 USD) y días laborables (1,573.5 USD) se separan por 897.0 USD. La mediana es más estable frente a los días atípicos porque no se deja arrastrar por valores extremos como los 320 USD de El Batán o los 3,781 USD de Samborondón.

## 3. Gráfico de puntos

* **Puntos por tienda (`figuras/puntos_ventas_tienda.png`):** Ordenadas por mediana descendente, se observa un escalonamiento desde Samborondón (1,858.0 USD) hasta El Batán (1,482.0 USD). El 50% central de las observaciones se ubica entre 1,515.8 USD (primer cuartil) y 2,316.2 USD (tercer cuartil). Destacan dos valores extremos: un pico en Samborondón (3,781 USD) y una caída fuerte en El Batán (320 USD).
* **Puntos por tipo de día (`figuras/puntos_ventas_tipo_dia.png`):** Al colorear por `tipo_dia`, los laborables se agrupan en la parte baja (mediana 1,573.5 USD) y los fines de semana en la parte alta (mediana 2,470.5 USD), con solapamiento entre aproximadamente 1,500 y 2,500 USD. El mínimo de 320 USD ocurrió en un fin de semana y el laborable más alto llegó a 2,534 USD.

![Ventas diarias por tienda](figuras/puntos_ventas_tienda.png)

![Ventas diarias por tienda y tipo de día](figuras/puntos_ventas_tipo_dia.png)

## 4. Histogramas y elección de intervalos

![Histograma con 10 intervalos](figuras/hist_bins10.png)

![Histograma con 20 intervalos](figuras/hist_bins20.png)

![Histograma con 40 intervalos](figuras/hist_bins40.png)

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | Muestra la forma general y el rango amplio (320 a 3,781 USD), con un bloque principal central. | Demasiado grueso: suaviza el valle entre los dos grupos y esconde la bimodalidad real. |
| 20 | Separa con claridad los dos picos (laborables y fines de semana) y deja visibles los extremos. | Es el equilibrio adecuado entre detalle y estabilidad visual. |
| 40 | Revela huecos y barras individuales de baja frecuencia cerca de los extremos. | Demasiado granular: genera ruido con barras de conteo 0 o 1 que dificultan leer la tendencia. |

**Bins elegidos:** 20 · **Justificación con conteos:** Con 20 intervalos sobre el rango 320–3,781 USD, los conteos (`1 0 0 0 4 12 16 26 13 10 4 7 15 10 0 0 0 1 0 1`) distinguen las dos zonas de concentración sin fragmentar excesivamente los 120 registros como ocurre con 40 bins.

La media global (1,868.3 USD) se ubica por encima de la mediana (1,731.5 USD), con una brecha de 136.8 USD. Se separan porque la distribución no es simétrica y la cola derecha (con ventas de fin de semana que llegan hasta 3,781 USD) empuja a la media hacia arriba.

## 5. Histograma por tipo de día

![Histograma de ventas por tipo de día](figuras/hist_por_tipo_dia.png)

En el gráfico de dos paneles (`figuras/hist_por_tipo_dia.png`), los días laborables forman un grupo más compacto y unimodal centrado alrededor de 1,573.5 USD (entre 1,025 USD y 2,534 USD), mientras que los fines de semana se agrupan más arriba alrededor de 2,470.5 USD (con el extremo inferior aislado en 320 USD). La forma bimodal del histograma general no es una propiedad intrínseca de todos los días, sino el resultado de mezclar dos regímenes de demanda distintos (laborables vs. fin de semana).

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---:|---|
| 2026-11-15 | Dom | El Batán | Fin de semana | 320 | Cierre parcial, corte eléctrico/sistema o error de registro en caja. |
| 2026-11-06 | Vie | Cumbayá | Laborable | 2,534 | Alta afluencia de viernes previa al fin de semana, promoción puntual o compra corporativa. |
| 2026-11-21 | Sáb | Samborondón | Fin de semana | 3,781 | Evento especial, promoción de lanzamiento o pico estacional de tráfico. |

Un valor como 2,534 USD puede parecer normal en el histograma total porque se superpone con la zona típica de los fines de semana (mediana 2,470.5 USD), pero al evaluarlo dentro de los días laborables (mediana 1,573.5 USD) resulta claramente atípico por situarse muy por encima del resto de su grupo.

## 7. Interpretación para gerencia

Las ventas diarias del piloto Express se comportan como dos mercados distintos: días laborables estables cerca de 1,573.5 USD y fines de semana significativamente más altos cerca de 2,470.5 USD, con Samborondón liderando en mediana y El Batán rezagada. Los días extremos (320 USD en fin de semana y picos de 2,534 USD y 3,781 USD) evidencian tanto riesgos operativos como oportunidades comerciales puntuales. Antes de escalar el formato, gerencia debería planificar turnos y stock de forma diferenciada por tipo de día, auditar la causa de la caída de 320 USD en El Batán y evaluar las condiciones que explicaron los picos en Samborondón y días laborables.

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
