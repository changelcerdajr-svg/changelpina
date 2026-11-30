# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 18.4 de 28 | corridas: 436
- Capital inicial: $1,000.00 | valor actual: $1,018.02 | P&L: $+18.02 (+1.80%)
- Efectivo libre: $407.42 | en ordenes abiertas: $456.74 (9) | en posiciones: $153.48 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $51.82 en 1 posiciones
- Ordenes virtuales: 727 colocadas, 162 llenadas, 393 tocadas sin llenarse (sorteo 30%), 163 expiradas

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
| $50.85 | 97.2c | 99.0c | deportes_previo |  | Will Persiku Kudus win on 2026-11-30? |
| $50.82 | 98.4c | 97.5c | deportes_previo |  | Southwestern Adventist Knights vs. Texas A&M-Corpus Christi Islanders |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7075 | abiertas: 707 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2005 | 98.73c | 99.35% | +0.62 pts | +0.27 a +0.97 | 13 |
| cripto_cierre | tocadas | 1371 | 98.55c | 99.05% | +0.50 pts | -0.01 a +1.02 | 13 |
| deportes_previo | todas | 4064 | 98.29c | 98.63% | +0.34 pts | -0.01 a +0.70 | 57 |
| deportes_previo | tocadas | 3366 | 98.26c | 98.56% | +0.30 pts | -0.10 a +0.70 | 50 |
| otros_cierre | todas | 872 | 98.86c | 99.43% | +0.56 pts | +0.06 a +1.07 | 5 |
| otros_cierre | tocadas | 564 | 98.70c | 99.11% | +0.41 pts | -0.37 a +1.19 | 5 |
| post_fin_95_97 | todas | 134 | 95.90c | 91.79% | -4.11 pts | -8.78 a +0.55 | 11 |
| post_fin_95_97 | tocadas | 118 | 95.92c | 90.68% | -5.24 pts | -10.51 a +0.02 | 11 |
| TOTAL | todas | 7075 | 98.44c | 98.81% | +0.37 pts | +0.12 a +0.62 | 86 |
| TOTAL | tocadas | 5419 | 98.33c | 98.57% | +0.24 pts | -0.07 a +0.55 | 79 |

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

Aun no hay veredicto: van 159 operaciones cerradas en 18.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
