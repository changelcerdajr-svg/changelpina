# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 17.3 de 28 | corridas: 408
- Capital inicial: $1,000.00 | valor actual: $1,008.64 | P&L: $+8.64 (+0.86%)
- Efectivo libre: $404.72 | en ordenes abiertas: $395.24 (8) | en posiciones: $208.84 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $51.82 en 1 posiciones
- Ordenes virtuales: 690 colocadas, 152 llenadas, 377 tocadas sin llenarse (sorteo 30%), 153 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 43 | 99.00c | 100.00% | 91.8-100.0% | +1.00 pts | $+21.91 | 0.27 |
| deportes_previo | 59 | 98.16c | 98.19% | 91.0-99.7% | +0.03 pts | $+0.43 | 0.33 |
| otros_cierre | 34 | 98.96c | 100.00% | 89.8-100.0% | +1.04 pts | $+18.44 | 0.38 |
| post_fin_95_97 | 11 | 95.97c | 90.60% | 62.3-98.4% | -5.37 pts | $-31.98 | 0.36 |
| TOTAL | 147 | 98.42c | 98.56% | 95.2-99.6% | +0.14 pts | $+8.80 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.82 | 98.5c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $50.43 | 95.0c | 95.0c | post_fin_95_97 |  | Arizona State vs. Arizona: O/U 61.5 |
| $50.01 | 99.8c | 99.8c | otros_cierre |  | Will the next Gemini Flash-Lite model (3.6+) be released on November 28, 2026? |
| $6.25 | 98.6c | 98.6c | deportes_previo |  | FC Mito Holly Hock vs. V-Varen Nagasaki: O/U 6.5 |
| $50.33 | 98.4c | 98.3c | deportes_previo |  | Çorum FK vs. Kocaelispor: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6656 | abiertas: 397 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1855 | 98.73c | 99.41% | +0.68 pts | +0.33 a +1.03 | 11 |
| cripto_cierre | tocadas | 1280 | 98.55c | 99.14% | +0.59 pts | +0.08 a +1.10 | 11 |
| deportes_previo | todas | 3846 | 98.30c | 98.58% | +0.29 pts | -0.08 a +0.66 | 56 |
| deportes_previo | tocadas | 3176 | 98.27c | 98.50% | +0.24 pts | -0.18 a +0.66 | 49 |
| otros_cierre | todas | 845 | 98.86c | 99.41% | +0.55 pts | +0.03 a +1.07 | 5 |
| otros_cierre | tocadas | 546 | 98.70c | 99.08% | +0.39 pts | -0.42 a +1.19 | 5 |
| post_fin_95_97 | todas | 110 | 95.91c | 91.82% | -4.09 pts | -9.24 a +1.06 | 9 |
| post_fin_95_97 | tocadas | 98 | 95.92c | 90.82% | -5.11 pts | -10.85 a +0.64 | 9 |
| TOTAL | todas | 6656 | 98.45c | 98.81% | +0.36 pts | +0.10 a +0.62 | 81 |
| TOTAL | tocadas | 5100 | 98.34c | 98.58% | +0.24 pts | -0.08 a +0.56 | 74 |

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

Aun no hay veredicto: van 147 operaciones cerradas en 17.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
