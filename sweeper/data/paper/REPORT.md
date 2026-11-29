# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 17.7 de 28 | corridas: 419
- Capital inicial: $1,000.00 | valor actual: $1,014.17 | P&L: $+14.17 (+1.42%)
- Efectivo libre: $406.58 | en ordenes abiertas: $448.75 (9) | en posiciones: $158.68 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $51.82 en 1 posiciones
- Ordenes virtuales: 705 colocadas, 156 llenadas, 382 tocadas sin llenarse (sorteo 30%), 158 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 43 | 99.00c | 100.00% | 91.8-100.0% | +1.00 pts | $+21.91 | 0.27 |
| deportes_previo | 62 | 98.14c | 98.25% | 91.4-99.7% | +0.11 pts | $+2.89 | 0.32 |
| otros_cierre | 35 | 98.98c | 100.00% | 90.1-100.0% | +1.02 pts | $+18.54 | 0.39 |
| post_fin_95_97 | 12 | 95.89c | 91.36% | 64.6-98.5% | -4.53 pts | $-29.32 | 0.33 |
| TOTAL | 152 | 98.40c | 98.60% | 95.3-99.6% | +0.20 pts | $+14.01 | 0.32 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.82 | 98.5c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $49.61 | 98.6c | 98.6c | otros_cierre |  | Will US gas hit $3.76 (High) the week of November 23? |
| $6.69 | 97.9c | 99.6c | deportes_previo |  | Spread: RC Deportivo A Coruña (-1.5) |
| $50.56 | 99.5c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $54,000 and $56,000 on November 29? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6730 | abiertas: 455 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1862 | 98.72c | 99.41% | +0.69 pts | +0.34 a +1.03 | 11 |
| cripto_cierre | tocadas | 1284 | 98.55c | 99.14% | +0.59 pts | +0.09 a +1.10 | 11 |
| deportes_previo | todas | 3883 | 98.30c | 98.60% | +0.30 pts | -0.07 a +0.67 | 56 |
| deportes_previo | tocadas | 3209 | 98.27c | 98.52% | +0.25 pts | -0.16 a +0.67 | 49 |
| otros_cierre | todas | 854 | 98.87c | 99.41% | +0.55 pts | +0.03 a +1.06 | 5 |
| otros_cierre | tocadas | 549 | 98.70c | 99.09% | +0.39 pts | -0.41 a +1.19 | 5 |
| post_fin_95_97 | todas | 131 | 95.92c | 91.60% | -4.31 pts | -9.08 a +0.45 | 11 |
| post_fin_95_97 | tocadas | 115 | 95.94c | 90.43% | -5.50 pts | -10.90 a -0.11 | 11 |
| TOTAL | todas | 6730 | 98.44c | 98.79% | +0.35 pts | +0.09 a +0.61 | 83 |
| TOTAL | tocadas | 5157 | 98.33c | 98.56% | +0.22 pts | -0.10 a +0.55 | 76 |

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
- 98.8c -> pago 0.0 | deportes_previo | no tocada | Milton Keynes Dons FC vs. Burton Albion FC: O/U 7.5

## Veredicto

Aun no hay veredicto: van 152 operaciones cerradas en 17.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
