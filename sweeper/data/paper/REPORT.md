# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 18.5 de 28 | corridas: 439
- Capital inicial: $1,000.00 | valor actual: $1,006.24 | P&L: $+6.24 (+0.62%)
- Efectivo libre: $413.51 | en ordenes abiertas: $350.92 (7) | en posiciones: $253.20 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $51.82 en 1 posiciones
- Ordenes virtuales: 731 colocadas, 164 llenadas, 394 tocadas sin llenarse (sorteo 30%), 166 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 46 | 99.01c | 100.00% | 92.3-100.0% | +0.99 pts | $+23.09 | 0.28 |
| deportes_previo | 64 | 98.13c | 98.28% | 91.7-99.7% | +0.16 pts | $+4.43 | 0.32 |
| otros_cierre | 37 | 98.99c | 100.00% | 90.6-100.0% | +1.01 pts | $+19.44 | 0.38 |
| post_fin_95_97 | 12 | 95.89c | 91.36% | 64.6-98.5% | -4.53 pts | $-29.32 | 0.33 |
| TOTAL | 159 | 98.42c | 98.65% | 95.5-99.7% | +0.24 pts | $+17.64 | 0.32 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.82 | 98.5c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $48.82 | 96.2c | 96.2c | post_fin_95_97 |  | Will 7+ ships transit the Strait of Hormuz on any day week of November 23? |
| $50.85 | 97.2c | 94.8c | deportes_previo |  | Will Persiku Kudus win on 2026-11-30? |
| $50.82 | 98.4c | 79.5c | deportes_previo |  | Southwestern Adventist Knights vs. Texas A&M-Corpus Christi Islanders |
| $50.90 | 98.9c | 98.4c | cripto_cierre |  | Will the price of Bitcoin be between $54,000 and $56,000 on November 30? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7106 | abiertas: 738 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2007 | 98.73c | 99.35% | +0.62 pts | +0.27 a +0.97 | 13 |
| cripto_cierre | tocadas | 1373 | 98.55c | 99.05% | +0.51 pts | -0.00 a +1.02 | 13 |
| deportes_previo | todas | 4078 | 98.29c | 98.48% | +0.19 pts | -0.17 a +0.55 | 70 |
| deportes_previo | tocadas | 3379 | 98.26c | 98.39% | +0.13 pts | -0.28 a +0.53 | 62 |
| otros_cierre | todas | 883 | 98.86c | 99.43% | +0.57 pts | +0.08 a +1.07 | 5 |
| otros_cierre | tocadas | 569 | 98.70c | 99.12% | +0.42 pts | -0.35 a +1.19 | 5 |
| post_fin_95_97 | todas | 138 | 95.89c | 92.03% | -3.86 pts | -8.39 a +0.68 | 11 |
| post_fin_95_97 | tocadas | 120 | 95.92c | 90.83% | -5.09 pts | -10.27 a +0.10 | 11 |
| TOTAL | todas | 7106 | 98.44c | 98.72% | +0.28 pts | +0.03 a +0.54 | 99 |
| TOTAL | tocadas | 5441 | 98.33c | 98.47% | +0.14 pts | -0.18 a +0.46 | 91 |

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

Aun no hay veredicto: van 159 operaciones cerradas en 18.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
