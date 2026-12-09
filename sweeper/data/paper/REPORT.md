# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 27.7 de 28 | corridas: 676
- Capital inicial: $1,000.00 | valor actual: $1,049.02 | P&L: $+49.02 (+4.90%)
- Efectivo libre: $448.21 | en ordenes abiertas: $311.67 (6) | en posiciones: $310.17 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $51.32 en 1 posiciones
- Ordenes virtuales: 1054 colocadas, 229 llenadas, 555 tocadas sin llenarse (sorteo 30%), 264 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 71 | 98.99c | 100.00% | 94.9-100.0% | +1.01 pts | $+36.83 | 0.28 |
| deportes_previo | 87 | 98.11c | 98.76% | 93.8-99.8% | +0.66 pts | $+28.11 | 0.33 |
| otros_cierre | 49 | 98.94c | 100.00% | 92.7-100.0% | +1.06 pts | $+26.36 | 0.79 |
| post_fin_95_97 | 16 | 95.97c | 93.51% | 71.7-98.9% | -2.47 pts | $-21.26 | 0.41 |
| TOTAL | 223 | 98.42c | 99.05% | 96.8-99.8% | +0.63 pts | $+70.04 | 0.42 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 58.8c | deportes_previo | si | Spread: FK Livyi Bereh (-2.5) |
| $51.27 | 98.0c | 98.0c | deportes_previo |  | FK Kolos Kovalivka vs. FK Polissia: O/U 6.5 |
| $52.26 | 97.4c | 96.2c | deportes_previo |  | Spread: Odisha FC (-2.5) |
| $50.71 | 98.4c | 99.9c | cripto_cierre |  | Will the price of Ethereum be above $1,300 on December 9? |
| $52.33 | 99.6c | 99.4c | cripto_cierre |  | Will the price of Bitcoin be between $54,000 and $56,000 on December 9? |
| $52.27 | 99.2c | 99.2c | cripto_cierre |  | Will the price of Ethereum be between $1,200 and $1,300 on December 9? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 11667 | abiertas: 405 | abiertas mas de 7 dias despues de su fecha de fin: 11

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3202 | 98.69c | 99.09% | +0.41 pts | +0.08 a +0.73 | 29 |
| cripto_cierre | tocadas | 2201 | 98.51c | 98.68% | +0.17 pts | -0.31 a +0.64 | 29 |
| deportes_previo | todas | 6346 | 98.31c | 98.42% | +0.11 pts | -0.18 a +0.41 | 113 |
| deportes_previo | tocadas | 5226 | 98.27c | 98.32% | +0.05 pts | -0.29 a +0.39 | 98 |
| otros_cierre | todas | 1929 | 98.91c | 99.53% | +0.63 pts | +0.32 a +0.93 | 9 |
| otros_cierre | tocadas | 1186 | 98.71c | 99.24% | +0.53 pts | +0.04 a +1.03 | 9 |
| post_fin_95_97 | todas | 190 | 95.88c | 94.21% | -1.67 pts | -5.00 a +1.66 | 11 |
| post_fin_95_97 | tocadas | 163 | 95.92c | 93.25% | -2.67 pts | -6.53 a +1.19 | 11 |
| TOTAL | todas | 11667 | 98.47c | 98.72% | +0.25 pts | +0.05 a +0.45 | 162 |
| TOTAL | tocadas | 8776 | 98.35c | 98.44% | +0.09 pts | -0.16 a +0.35 | 147 |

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

Aun no hay veredicto: van 223 operaciones cerradas en 27.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
