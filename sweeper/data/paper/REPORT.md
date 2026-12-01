# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 19.3 de 28 | corridas: 459
- Capital inicial: $1,000.00 | valor actual: $1,021.96 | P&L: $+21.96 (+2.20%)
- Efectivo libre: $408.86 | en ordenes abiertas: $460.01 (10) | en posiciones: $151.63 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $51.82 en 1 posiciones
- Ordenes virtuales: 755 colocadas, 165 llenadas, 408 tocadas sin llenarse (sorteo 30%), 172 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 47 | 99.01c | 100.00% | 92.4-100.0% | +0.99 pts | $+23.65 | 0.28 |
| deportes_previo | 66 | 98.12c | 98.34% | 91.9-99.7% | +0.22 pts | $+6.73 | 0.33 |
| otros_cierre | 37 | 98.99c | 100.00% | 90.6-100.0% | +1.01 pts | $+19.44 | 0.38 |
| post_fin_95_97 | 12 | 95.89c | 91.36% | 64.6-98.5% | -4.53 pts | $-29.32 | 0.33 |
| TOTAL | 162 | 98.41c | 98.68% | 95.6-99.7% | +0.27 pts | $+20.50 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.82 | 98.5c | 98.0c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $48.82 | 96.2c | 97.8c | post_fin_95_97 |  | Will 7+ ships transit the Strait of Hormuz on any day week of November 23? |
| $50.99 | 98.1c | 99.8c | cripto_cierre |  | Will Bitcoin dip to $55,000 in November? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7662 | abiertas: 739 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2088 | 98.73c | 99.38% | +0.65 pts | +0.31 a +0.99 | 13 |
| cripto_cierre | tocadas | 1419 | 98.54c | 99.08% | +0.54 pts | +0.05 a +1.04 | 13 |
| deportes_previo | todas | 4177 | 98.29c | 98.49% | +0.20 pts | -0.16 a +0.56 | 71 |
| deportes_previo | tocadas | 3447 | 98.26c | 98.39% | +0.13 pts | -0.28 a +0.53 | 63 |
| otros_cierre | todas | 1242 | 98.91c | 99.44% | +0.53 pts | +0.11 a +0.95 | 7 |
| otros_cierre | tocadas | 790 | 98.73c | 99.11% | +0.38 pts | -0.27 a +1.04 | 7 |
| post_fin_95_97 | todas | 155 | 95.86c | 92.90% | -2.95 pts | -7.01 a +1.10 | 11 |
| post_fin_95_97 | tocadas | 136 | 95.89c | 91.91% | -3.98 pts | -8.58 a +0.62 | 11 |
| TOTAL | todas | 7662 | 98.46c | 98.77% | +0.31 pts | +0.07 a +0.55 | 102 |
| TOTAL | tocadas | 5792 | 98.34c | 98.51% | +0.17 pts | -0.14 a +0.47 | 94 |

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

Aun no hay veredicto: van 162 operaciones cerradas en 19.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
