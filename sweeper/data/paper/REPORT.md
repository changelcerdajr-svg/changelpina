# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 27.0 de 28 | corridas: 660
- Capital inicial: $1,000.00 | valor actual: $1,061.98 | P&L: $+61.98 (+6.20%)
- Efectivo libre: $378.06 | en ordenes abiertas: $424.37 (8) | en posiciones: $263.27 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1036 colocadas, 223 llenadas, 547 tocadas sin llenarse (sorteo 30%), 258 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 69 | 98.98c | 100.00% | 94.7-100.0% | +1.02 pts | $+36.30 | 0.28 |
| deportes_previo | 86 | 98.12c | 98.75% | 93.7-99.8% | +0.63 pts | $+26.53 | 0.34 |
| otros_cierre | 48 | 98.94c | 100.00% | 92.6-100.0% | +1.06 pts | $+25.94 | 0.80 |
| post_fin_95_97 | 15 | 95.92c | 93.06% | 70.2-98.8% | -2.86 pts | $-23.06 | 0.39 |
| TOTAL | 218 | 98.42c | 99.02% | 96.7-99.7% | +0.60 pts | $+65.70 | 0.42 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 89.7c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $52.83 | 96.7c | 99.8c | post_fin_95_97 |  | Will the highest temperature in Atlanta be between 58-59°F on December 8? |
| $53.01 | 97.1c | 96.5c | deportes_previo |  | Spread: CA Bucaramanga (-2.5) |
| $53.01 | 99.7c | 99.8c | cripto_cierre |  | Will Bitcoin reach $54,000 on December 8? |
| $53.11 | 99.3c | 99.3c | cripto_cierre |  | Will Ethereum reach $1,600 on December 8? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 11489 | abiertas: 284 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3135 | 98.69c | 99.07% | +0.38 pts | +0.05 a +0.71 | 29 |
| cripto_cierre | tocadas | 2154 | 98.52c | 98.65% | +0.13 pts | -0.35 a +0.62 | 29 |
| deportes_previo | todas | 6267 | 98.31c | 98.40% | +0.09 pts | -0.20 a +0.39 | 113 |
| deportes_previo | tocadas | 5149 | 98.27c | 98.29% | +0.03 pts | -0.32 a +0.37 | 98 |
| otros_cierre | todas | 1901 | 98.91c | 99.53% | +0.62 pts | +0.31 a +0.93 | 9 |
| otros_cierre | tocadas | 1169 | 98.71c | 99.23% | +0.52 pts | +0.02 a +1.02 | 9 |
| post_fin_95_97 | todas | 186 | 95.88c | 94.09% | -1.79 pts | -5.19 a +1.61 | 11 |
| post_fin_95_97 | tocadas | 159 | 95.91c | 93.08% | -2.83 pts | -6.79 a +1.12 | 11 |
| TOTAL | todas | 11489 | 98.47c | 98.70% | +0.23 pts | +0.03 a +0.43 | 162 |
| TOTAL | tocadas | 8631 | 98.35c | 98.41% | +0.07 pts | -0.19 a +0.32 | 147 |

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

Aun no hay veredicto: van 218 operaciones cerradas en 27.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
