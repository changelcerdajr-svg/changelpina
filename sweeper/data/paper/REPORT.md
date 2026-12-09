# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 27.5 de 28 | corridas: 672
- Capital inicial: $1,000.00 | valor actual: $1,046.61 | P&L: $+46.61 (+4.66%)
- Efectivo libre: $446.96 | en ordenes abiertas: $416.02 (8) | en posiciones: $206.63 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1049 colocadas, 226 llenadas, 551 tocadas sin llenarse (sorteo 30%), 264 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 71 | 98.99c | 100.00% | 94.9-100.0% | +1.01 pts | $+36.83 | 0.28 |
| deportes_previo | 87 | 98.11c | 98.76% | 93.8-99.8% | +0.66 pts | $+28.11 | 0.33 |
| otros_cierre | 48 | 98.94c | 100.00% | 92.6-100.0% | +1.06 pts | $+25.94 | 0.80 |
| post_fin_95_97 | 16 | 95.97c | 93.51% | 71.7-98.9% | -2.47 pts | $-21.26 | 0.41 |
| TOTAL | 222 | 98.42c | 99.04% | 96.8-99.8% | +0.63 pts | $+69.62 | 0.42 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 55.1c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $52.26 | 97.4c | 97.2c | deportes_previo |  | Spread: Odisha FC (-2.5) |
| $50.71 | 98.4c | 98.4c | cripto_cierre |  | Will the price of Ethereum be above $1,300 on December 9? |
| $52.34 | 99.2c | 99.2c | otros_cierre |  | Will Donald Trump rank in Google’s Top 5 Most Searched People of 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 11644 | abiertas: 368 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3185 | 98.69c | 99.09% | +0.40 pts | +0.07 a +0.73 | 29 |
| cripto_cierre | tocadas | 2196 | 98.52c | 98.68% | +0.16 pts | -0.31 a +0.64 | 29 |
| deportes_previo | todas | 6346 | 98.31c | 98.42% | +0.11 pts | -0.18 a +0.41 | 113 |
| deportes_previo | tocadas | 5226 | 98.27c | 98.32% | +0.05 pts | -0.29 a +0.39 | 98 |
| otros_cierre | todas | 1923 | 98.91c | 99.53% | +0.63 pts | +0.32 a +0.93 | 9 |
| otros_cierre | tocadas | 1181 | 98.71c | 99.24% | +0.53 pts | +0.03 a +1.02 | 9 |
| post_fin_95_97 | todas | 190 | 95.88c | 94.21% | -1.67 pts | -5.00 a +1.66 | 11 |
| post_fin_95_97 | tocadas | 163 | 95.92c | 93.25% | -2.67 pts | -6.53 a +1.19 | 11 |
| TOTAL | todas | 11644 | 98.47c | 98.72% | +0.25 pts | +0.05 a +0.45 | 162 |
| TOTAL | tocadas | 8766 | 98.35c | 98.44% | +0.09 pts | -0.16 a +0.35 | 147 |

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

Aun no hay veredicto: van 222 operaciones cerradas en 27.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
