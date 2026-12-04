# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 23.0 de 28 | corridas: 553
- Capital inicial: $1,000.00 | valor actual: $1,040.82 | P&L: $+40.82 (+4.08%)
- Efectivo libre: $320.25 | en ordenes abiertas: $674.31 (13) | en posiciones: $51.32 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 889 colocadas, 195 llenadas, 474 tocadas sin llenarse (sorteo 30%), 207 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 58 | 99.02c | 100.00% | 93.8-100.0% | +0.98 pts | $+29.04 | 0.28 |
| deportes_previo | 78 | 98.11c | 98.61% | 93.1-99.8% | +0.50 pts | $+18.75 | 0.33 |
| otros_cierre | 44 | 98.94c | 100.00% | 92.0-100.0% | +1.06 pts | $+23.66 | 0.81 |
| post_fin_95_97 | 14 | 95.96c | 92.56% | 68.5-98.7% | -3.40 pts | $-25.57 | 0.42 |
| TOTAL | 194 | 98.42c | 98.90% | 96.3-99.7% | +0.48 pts | $+45.88 | 0.43 |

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

- Resueltas: 9457 | abiertas: 711 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2658 | 98.73c | 99.21% | +0.48 pts | +0.15 a +0.82 | 21 |
| cripto_cierre | tocadas | 1793 | 98.54c | 98.83% | +0.29 pts | -0.21 a +0.79 | 21 |
| deportes_previo | todas | 5028 | 98.30c | 98.40% | +0.10 pts | -0.23 a +0.44 | 90 |
| deportes_previo | tocadas | 4169 | 98.26c | 98.25% | -0.01 pts | -0.40 a +0.37 | 82 |
| otros_cierre | todas | 1611 | 98.91c | 99.50% | +0.59 pts | +0.25 a +0.94 | 8 |
| otros_cierre | tocadas | 1003 | 98.73c | 99.20% | +0.47 pts | -0.08 a +1.03 | 8 |
| post_fin_95_97 | todas | 160 | 95.88c | 93.12% | -2.75 pts | -6.69 a +1.18 | 11 |
| post_fin_95_97 | tocadas | 140 | 95.90c | 92.14% | -3.76 pts | -8.23 a +0.71 | 11 |
| TOTAL | todas | 9457 | 98.48c | 98.73% | +0.25 pts | +0.03 a +0.47 | 130 |
| TOTAL | tocadas | 7105 | 98.35c | 98.41% | +0.06 pts | -0.23 a +0.34 | 122 |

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

Aun no hay veredicto: van 194 operaciones cerradas en 23.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
