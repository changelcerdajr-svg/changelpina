# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 27.0 de 28 | corridas: 658
- Capital inicial: $1,000.00 | valor actual: $1,060.13 | P&L: $+60.13 (+6.01%)
- Efectivo libre: $377.27 | en ordenes abiertas: $370.80 (7) | en posiciones: $315.42 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1031 colocadas, 222 llenadas, 544 tocadas sin llenarse (sorteo 30%), 258 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 68 | 99.00c | 100.00% | 94.7-100.0% | +1.00 pts | $+34.94 | 0.28 |
| deportes_previo | 86 | 98.12c | 98.75% | 93.7-99.8% | +0.63 pts | $+26.53 | 0.34 |
| otros_cierre | 47 | 98.95c | 100.00% | 92.4-100.0% | +1.05 pts | $+25.09 | 0.82 |
| post_fin_95_97 | 15 | 95.92c | 93.06% | 70.2-98.8% | -2.86 pts | $-23.06 | 0.39 |
| TOTAL | 216 | 98.43c | 99.01% | 96.7-99.7% | +0.59 pts | $+63.49 | 0.43 |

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
| $53.01 | 97.5c | 97.5c | cripto_cierre |  | Tesla (TSLA) Up or Down on December 8? |
| $52.26 | 98.4c | 98.4c | otros_cierre |  | Will Microsoft (MSFT) close above $430 on December 8? |
| $53.01 | 97.1c | 97.1c | deportes_previo |  | Spread: CA Bucaramanga (-2.5) |
| $53.01 | 99.7c | 99.8c | cripto_cierre |  | Will Bitcoin reach $54,000 on December 8? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 11399 | abiertas: 366 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3135 | 98.69c | 99.07% | +0.38 pts | +0.05 a +0.71 | 29 |
| cripto_cierre | tocadas | 2154 | 98.52c | 98.65% | +0.13 pts | -0.35 a +0.62 | 29 |
| deportes_previo | todas | 6182 | 98.31c | 98.43% | +0.12 pts | -0.18 a +0.42 | 110 |
| deportes_previo | tocadas | 5077 | 98.26c | 98.33% | +0.06 pts | -0.28 a +0.40 | 95 |
| otros_cierre | todas | 1896 | 98.91c | 99.53% | +0.62 pts | +0.31 a +0.93 | 9 |
| otros_cierre | tocadas | 1166 | 98.71c | 99.23% | +0.52 pts | +0.01 a +1.02 | 9 |
| post_fin_95_97 | todas | 186 | 95.88c | 94.09% | -1.79 pts | -5.19 a +1.61 | 11 |
| post_fin_95_97 | tocadas | 159 | 95.91c | 93.08% | -2.83 pts | -6.79 a +1.12 | 11 |
| TOTAL | todas | 11399 | 98.47c | 98.72% | +0.24 pts | +0.04 a +0.45 | 159 |
| TOTAL | tocadas | 8556 | 98.35c | 98.43% | +0.09 pts | -0.17 a +0.35 | 144 |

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

Aun no hay veredicto: van 216 operaciones cerradas en 27.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
