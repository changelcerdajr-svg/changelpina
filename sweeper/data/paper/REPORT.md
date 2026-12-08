# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 26.7 de 28 | corridas: 653
- Capital inicial: $1,000.00 | valor actual: $1,056.60 | P&L: $+56.60 (+5.66%)
- Efectivo libre: $378.74 | en ordenes abiertas: $473.21 (9) | en posiciones: $209.82 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1020 colocadas, 218 llenadas, 539 tocadas sin llenarse (sorteo 30%), 254 expiradas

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
| $52.83 | 96.7c | 96.7c | post_fin_95_97 |  | Will the highest temperature in Atlanta be between 58-59°F on December 8? |
| $52.84 | 97.9c | 96.8c | deportes_previo |  | L.R. Vicenza vs. Mantova 1911: O/U 6.5 |
| $52.84 | 98.9c | 99.9c | cripto_cierre |  | Will the price of Bitcoin be between $52,000 and $54,000 on December 8? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 11299 | abiertas: 385 | abiertas mas de 7 dias despues de su fecha de fin: 15

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3085 | 98.70c | 99.06% | +0.36 pts | +0.02 a +0.70 | 29 |
| cripto_cierre | tocadas | 2119 | 98.52c | 98.63% | +0.11 pts | -0.39 a +0.60 | 29 |
| deportes_previo | todas | 6145 | 98.31c | 98.42% | +0.11 pts | -0.19 a +0.41 | 110 |
| deportes_previo | tocadas | 5042 | 98.26c | 98.31% | +0.05 pts | -0.29 a +0.40 | 95 |
| otros_cierre | todas | 1883 | 98.90c | 99.52% | +0.62 pts | +0.31 a +0.93 | 9 |
| otros_cierre | tocadas | 1160 | 98.71c | 99.22% | +0.52 pts | +0.01 a +1.02 | 9 |
| post_fin_95_97 | todas | 186 | 95.88c | 94.09% | -1.79 pts | -5.19 a +1.61 | 11 |
| post_fin_95_97 | tocadas | 159 | 95.91c | 93.08% | -2.83 pts | -6.79 a +1.12 | 11 |
| TOTAL | todas | 11299 | 98.47c | 98.71% | +0.23 pts | +0.03 a +0.44 | 159 |
| TOTAL | tocadas | 8480 | 98.35c | 98.42% | +0.07 pts | -0.18 a +0.33 | 144 |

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

Aun no hay veredicto: van 214 operaciones cerradas en 26.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
