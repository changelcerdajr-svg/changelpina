# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 26.4 de 28 | corridas: 643
- Capital inicial: $1,000.00 | valor actual: $1,056.71 | P&L: $+56.71 (+5.67%)
- Efectivo libre: $430.26 | en ordenes abiertas: $580.18 (11) | en posiciones: $51.32 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1004 colocadas, 215 llenadas, 531 tocadas sin llenarse (sorteo 30%), 247 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 67 | 99.00c | 100.00% | 94.6-100.0% | +1.00 pts | $+34.35 | 0.28 |
| deportes_previo | 85 | 98.12c | 98.73% | 93.6-99.8% | +0.61 pts | $+25.39 | 0.34 |
| otros_cierre | 47 | 98.95c | 100.00% | 92.4-100.0% | +1.05 pts | $+25.09 | 0.82 |
| post_fin_95_97 | 15 | 95.92c | 93.06% | 70.2-98.8% | -2.86 pts | $-23.06 | 0.39 |
| TOTAL | 214 | 98.43c | 99.00% | 96.7-99.7% | +0.58 pts | $+61.77 | 0.43 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 89.7c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 11249 | abiertas: 319 | abiertas mas de 7 dias despues de su fecha de fin: 17

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3068 | 98.70c | 99.05% | +0.36 pts | +0.01 a +0.70 | 29 |
| cripto_cierre | tocadas | 2109 | 98.53c | 98.62% | +0.10 pts | -0.40 a +0.59 | 29 |
| deportes_previo | todas | 6132 | 98.31c | 98.48% | +0.17 pts | -0.13 a +0.47 | 103 |
| deportes_previo | tocadas | 5036 | 98.26c | 98.33% | +0.07 pts | -0.27 a +0.41 | 93 |
| otros_cierre | todas | 1864 | 98.91c | 99.52% | +0.61 pts | +0.30 a +0.93 | 9 |
| otros_cierre | tocadas | 1149 | 98.71c | 99.22% | +0.50 pts | -0.01 a +1.02 | 9 |
| post_fin_95_97 | todas | 185 | 95.87c | 94.05% | -1.82 pts | -5.24 a +1.60 | 11 |
| post_fin_95_97 | tocadas | 158 | 95.91c | 93.04% | -2.87 pts | -6.85 a +1.11 | 11 |
| TOTAL | todas | 11249 | 98.47c | 98.73% | +0.26 pts | +0.06 a +0.46 | 152 |
| TOTAL | tocadas | 8452 | 98.35c | 98.43% | +0.08 pts | -0.18 a +0.34 | 142 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 8.5
- 99.4c -> pago 0.0 | otros_cierre | tocada | Will Paul Cézanne's “Arlequin” sell for between $110m and $120m at auction?
- 99.4c -> pago 0.0 | deportes_previo | tocada | Spread: Preston North End FC (-3.5)
- 99.3c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin dip to $52,000 on December 3?
- 99.2c -> pago 0.0 | deportes_previo | tocada | FC UTA Arad vs. Universitatea Craiova CS: O/U 7.5
- 99.1c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin dip to $69,000 on November 12?
- 99.1c -> pago 0.0 | otros_cierre | tocada | Will Microsoft (MSFT) close above $500 on November 19?
- 99.0c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 7.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | CD Atlético Paso vs. Sevilla FC: O/U 8.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | Anthropic vs OpenAI - greater valuation growth November 2026

## Veredicto

Aun no hay veredicto: van 214 operaciones cerradas en 26.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
