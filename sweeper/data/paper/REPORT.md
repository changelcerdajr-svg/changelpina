# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 18.9 de 28 | corridas: 449
- Capital inicial: $1,000.00 | valor actual: $1,019.53 | P&L: $+19.53 (+1.95%)
- Efectivo libre: $413.56 | en ordenes abiertas: $403.66 (9) | en posiciones: $202.45 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $51.82 en 1 posiciones
- Ordenes virtuales: 742 colocadas, 165 llenadas, 399 tocadas sin llenarse (sorteo 30%), 169 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 47 | 99.01c | 100.00% | 92.4-100.0% | +0.99 pts | $+23.65 | 0.28 |
| deportes_previo | 65 | 98.11c | 98.31% | 91.8-99.7% | +0.20 pts | $+5.90 | 0.32 |
| otros_cierre | 37 | 98.99c | 100.00% | 90.6-100.0% | +1.01 pts | $+19.44 | 0.38 |
| post_fin_95_97 | 12 | 95.89c | 91.36% | 64.6-98.5% | -4.53 pts | $-29.32 | 0.33 |
| TOTAL | 161 | 98.41c | 98.67% | 95.6-99.7% | +0.26 pts | $+19.67 | 0.32 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.82 | 98.5c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $48.82 | 96.2c | 95.1c | post_fin_95_97 |  | Will 7+ ships transit the Strait of Hormuz on any day week of November 23? |
| $50.82 | 98.4c | 99.4c | deportes_previo |  | Southwestern Adventist Knights vs. Texas A&M-Corpus Christi Islanders |
| $50.99 | 98.1c | 98.1c | cripto_cierre |  | Will Bitcoin dip to $55,000 in November? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7218 | abiertas: 953 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2074 | 98.73c | 99.37% | +0.64 pts | +0.30 a +0.98 | 13 |
| cripto_cierre | tocadas | 1408 | 98.55c | 99.08% | +0.53 pts | +0.03 a +1.03 | 13 |
| deportes_previo | todas | 4087 | 98.29c | 98.48% | +0.19 pts | -0.17 a +0.56 | 70 |
| deportes_previo | tocadas | 3388 | 98.26c | 98.39% | +0.13 pts | -0.28 a +0.54 | 62 |
| otros_cierre | todas | 903 | 98.87c | 99.22% | +0.36 pts | -0.22 a +0.93 | 7 |
| otros_cierre | tocadas | 584 | 98.71c | 98.80% | +0.09 pts | -0.80 a +0.97 | 7 |
| post_fin_95_97 | todas | 154 | 95.86c | 92.86% | -3.01 pts | -7.09 a +1.08 | 11 |
| post_fin_95_97 | tocadas | 135 | 95.90c | 91.85% | -4.04 pts | -8.68 a +0.59 | 11 |
| TOTAL | todas | 7218 | 98.44c | 98.71% | +0.27 pts | +0.02 a +0.53 | 101 |
| TOTAL | tocadas | 5515 | 98.32c | 98.45% | +0.13 pts | -0.19 a +0.44 | 93 |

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

Aun no hay veredicto: van 161 operaciones cerradas en 18.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
