# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 19.4 de 28 | corridas: 463
- Capital inicial: $1,000.00 | valor actual: $1,023.14 | P&L: $+23.14 (+2.31%)
- Efectivo libre: $409.00 | en ordenes abiertas: $564.45 (12) | en posiciones: $48.82 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 762 colocadas, 165 llenadas, 411 tocadas sin llenarse (sorteo 30%), 174 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 48 | 98.99c | 100.00% | 92.6-100.0% | +1.01 pts | $+24.64 | 0.29 |
| deportes_previo | 66 | 98.12c | 98.34% | 91.9-99.7% | +0.22 pts | $+6.73 | 0.33 |
| otros_cierre | 38 | 98.97c | 100.00% | 90.8-100.0% | +1.03 pts | $+20.23 | 0.72 |
| post_fin_95_97 | 12 | 95.89c | 91.36% | 64.6-98.5% | -4.53 pts | $-29.32 | 0.33 |
| TOTAL | 164 | 98.41c | 98.69% | 95.7-99.7% | +0.28 pts | $+22.28 | 0.41 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $48.82 | 96.2c | 97.9c | post_fin_95_97 |  | Will 7+ ships transit the Strait of Hormuz on any day week of November 23? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7912 | abiertas: 548 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2177 | 98.73c | 99.40% | +0.67 pts | +0.35 a +0.99 | 13 |
| cripto_cierre | tocadas | 1469 | 98.54c | 99.12% | +0.57 pts | +0.09 a +1.05 | 13 |
| deportes_previo | todas | 4182 | 98.29c | 98.47% | +0.18 pts | -0.18 a +0.54 | 72 |
| deportes_previo | tocadas | 3452 | 98.26c | 98.36% | +0.10 pts | -0.30 a +0.51 | 64 |
| otros_cierre | todas | 1398 | 98.91c | 99.50% | +0.59 pts | +0.22 a +0.96 | 7 |
| otros_cierre | tocadas | 877 | 98.73c | 99.20% | +0.48 pts | -0.12 a +1.07 | 7 |
| post_fin_95_97 | todas | 155 | 95.86c | 92.90% | -2.95 pts | -7.01 a +1.10 | 11 |
| post_fin_95_97 | tocadas | 136 | 95.89c | 91.91% | -3.98 pts | -8.58 a +0.62 | 11 |
| TOTAL | todas | 7912 | 98.47c | 98.80% | +0.33 pts | +0.09 a +0.56 | 103 |
| TOTAL | tocadas | 5934 | 98.34c | 98.53% | +0.18 pts | -0.12 a +0.48 | 95 |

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

Aun no hay veredicto: van 164 operaciones cerradas en 19.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
