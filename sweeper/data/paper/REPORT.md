# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 28.5 de 28 | corridas: 699
- Capital inicial: $1,000.00 | valor actual: $1,057.82 | P&L: $+57.82 (+5.78%)
- Efectivo libre: $1,027.20 | en ordenes abiertas: $0.00 (0) | en posiciones: $51.32 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $51.32 en 1 posiciones
- Ordenes virtuales: 1069 colocadas, 233 llenadas, 561 tocadas sin llenarse (sorteo 30%), 275 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 76 | 98.97c | 100.00% | 95.2-100.0% | +1.03 pts | $+40.28 | 0.28 |
| deportes_previo | 89 | 98.10c | 98.79% | 93.9-99.8% | +0.70 pts | $+30.55 | 0.33 |
| otros_cierre | 50 | 98.93c | 100.00% | 92.9-100.0% | +1.07 pts | $+27.22 | 0.77 |
| post_fin_95_97 | 17 | 96.02c | 93.89% | 73.0-99.0% | -2.13 pts | $-19.52 | 0.43 |
| TOTAL | 232 | 98.41c | 99.09% | 96.9-99.8% | +0.67 pts | $+78.53 | 0.42 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 59.4c | deportes_previo | si | Spread: FK Livyi Bereh (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 12041 | abiertas: 137 | abiertas mas de 7 dias despues de su fecha de fin: 8

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3303 | 98.68c | 99.12% | +0.44 pts | +0.12 a +0.76 | 29 |
| cripto_cierre | tocadas | 2256 | 98.51c | 98.71% | +0.21 pts | -0.26 a +0.67 | 29 |
| deportes_previo | todas | 6508 | 98.31c | 98.41% | +0.10 pts | -0.19 a +0.39 | 118 |
| deportes_previo | tocadas | 5364 | 98.27c | 98.29% | +0.03 pts | -0.31 a +0.36 | 103 |
| otros_cierre | todas | 2039 | 98.92c | 99.56% | +0.64 pts | +0.35 a +0.92 | 9 |
| otros_cierre | tocadas | 1220 | 98.72c | 99.26% | +0.55 pts | +0.06 a +1.03 | 9 |
| post_fin_95_97 | todas | 191 | 95.89c | 94.24% | -1.65 pts | -4.96 a +1.66 | 11 |
| post_fin_95_97 | tocadas | 164 | 95.93c | 93.29% | -2.63 pts | -6.47 a +1.21 | 11 |
| TOTAL | todas | 12041 | 98.48c | 98.73% | +0.26 pts | +0.06 a +0.45 | 167 |
| TOTAL | tocadas | 9004 | 98.35c | 98.44% | +0.09 pts | -0.16 a +0.34 | 152 |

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

Positivo en papel: edge +0.68 pts por dolar invertido y +5.78% sobre el capital, ya con el supuesto de 30% de llenado. Ojo: es simulacion; el llenado real, la profundidad del libro y los mercados que se quedan sin resolver pueden cambiar el resultado.
