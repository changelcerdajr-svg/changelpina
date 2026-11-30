# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 18.1 de 28 | corridas: 429
- Capital inicial: $1,000.00 | valor actual: $1,016.80 | P&L: $+16.80 (+1.68%)
- Efectivo libre: $406.94 | en ordenes abiertas: $405.90 (8) | en posiciones: $203.68 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $51.82 en 1 posiciones
- Ordenes virtuales: 719 colocadas, 160 llenadas, 390 tocadas sin llenarse (sorteo 30%), 161 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 44 | 99.01c | 100.00% | 92.0-100.0% | +0.99 pts | $+22.16 | 0.28 |
| deportes_previo | 64 | 98.13c | 98.28% | 91.7-99.7% | +0.16 pts | $+4.43 | 0.32 |
| otros_cierre | 36 | 98.97c | 100.00% | 90.4-100.0% | +1.03 pts | $+19.24 | 0.38 |
| post_fin_95_97 | 12 | 95.89c | 91.36% | 64.6-98.5% | -4.53 pts | $-29.32 | 0.33 |
| TOTAL | 156 | 98.40c | 98.63% | 95.4-99.6% | +0.23 pts | $+16.52 | 0.32 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.82 | 98.5c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $50.29 | 99.6c | 99.8c | otros_cierre |  | Will there be ≤6 earthquakes of 5.5 or above magnitude worldwide? |
| $50.75 | 99.6c | 99.7c | cripto_cierre |  | Will Ethereum reach $1,900 November 23-29? |
| $50.82 | 98.6c | 99.2c | cripto_cierre |  | Will Ethereum dip to $1,500 November 23-29? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6935 | abiertas: 372 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1920 | 98.73c | 99.32% | +0.59 pts | +0.23 a +0.96 | 13 |
| cripto_cierre | tocadas | 1312 | 98.55c | 99.01% | +0.46 pts | -0.08 a +0.99 | 13 |
| deportes_previo | todas | 4027 | 98.29c | 98.62% | +0.33 pts | -0.03 a +0.69 | 57 |
| deportes_previo | tocadas | 3334 | 98.26c | 98.55% | +0.28 pts | -0.12 a +0.69 | 50 |
| otros_cierre | todas | 854 | 98.87c | 99.41% | +0.55 pts | +0.03 a +1.06 | 5 |
| otros_cierre | tocadas | 549 | 98.70c | 99.09% | +0.39 pts | -0.41 a +1.19 | 5 |
| post_fin_95_97 | todas | 134 | 95.90c | 91.79% | -4.11 pts | -8.78 a +0.55 | 11 |
| post_fin_95_97 | tocadas | 118 | 95.92c | 90.68% | -5.24 pts | -10.51 a +0.02 | 11 |
| TOTAL | todas | 6935 | 98.44c | 98.78% | +0.34 pts | +0.09 a +0.60 | 86 |
| TOTAL | tocadas | 5313 | 98.33c | 98.54% | +0.21 pts | -0.11 a +0.53 | 79 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 8.5
- 99.4c -> pago 0.0 | otros_cierre | tocada | Will Paul Cézanne's “Arlequin” sell for between $110m and $120m at auction?
- 99.4c -> pago 0.0 | deportes_previo | tocada | Spread: Preston North End FC (-3.5)
- 99.2c -> pago 0.0 | deportes_previo | tocada | FC UTA Arad vs. Universitatea Craiova CS: O/U 7.5
- 99.1c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin dip to $69,000 on November 12?
- 99.1c -> pago 0.0 | otros_cierre | tocada | Will Microsoft (MSFT) close above $500 on November 19?
- 99.0c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 7.5
- 98.9c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $275 on November 19?
- 98.9c -> pago 0.0 | deportes_previo | tocada | Dundee FC vs. Heart of Midlothian FC: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: FC Augsburg (-3.5)

## Veredicto

Aun no hay veredicto: van 156 operaciones cerradas en 18.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
