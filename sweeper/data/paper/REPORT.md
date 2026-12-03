# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 21.8 de 28 | corridas: 522
- Capital inicial: $1,000.00 | valor actual: $1,034.55 | P&L: $+34.55 (+3.45%)
- Efectivo libre: $311.62 | en ordenes abiertas: $309.81 (6) | en posiciones: $411.77 (9)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 838 colocadas, 186 llenadas, 451 tocadas sin llenarse (sorteo 30%), 195 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 51 | 99.03c | 100.00% | 93.0-100.0% | +0.97 pts | $+25.31 | 0.29 |
| deportes_previo | 74 | 98.11c | 98.53% | 92.7-99.8% | +0.42 pts | $+14.74 | 0.33 |
| otros_cierre | 39 | 98.98c | 100.00% | 91.0-100.0% | +1.02 pts | $+20.54 | 0.70 |
| post_fin_95_97 | 13 | 95.91c | 91.99% | 66.7-98.6% | -3.92 pts | $-27.39 | 0.41 |
| TOTAL | 177 | 98.41c | 98.79% | 96.0-99.7% | +0.38 pts | $+33.20 | 0.40 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $7.39 | 98.8c | 99.6c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $47.19 | 98.6c | 99.9c | otros_cierre |  | Will Jensen Huang say "Blackwell" during his GTC Washington, D.C. keynote? |
| $47.67 | 98.4c | 98.9c | otros_cierre |  | Will Jensen Huang say "Colette" or "Kress" during his GTC Washington, D.C. keyno |
| $51.32 | 99.5c | 99.0c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $51.71 | 96.6c | 96.6c | post_fin_95_97 |  | Will the highest temperature in Miami be between 82-83°F on December 3? |
| $51.60 | 98.4c | 98.4c | deportes_previo |  | Al Shabab Saudi Club vs. Al Ettifaq Saudi Club: O/U 7.5 |
| $51.61 | 99.7c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,200 on December 3? |
| $51.61 | 99.1c | 99.6c | cripto_cierre |  | Will the price of Ethereum be above $1,300 on December 3? |
| $51.67 | 98.9c | 99.6c | cripto_cierre |  | Will the price of Bitcoin be between $58,000 and $60,000 on December 3? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 8957 | abiertas: 465 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2467 | 98.72c | 99.39% | +0.67 pts | +0.36 a +0.97 | 15 |
| cripto_cierre | tocadas | 1654 | 98.54c | 99.09% | +0.56 pts | +0.10 a +1.01 | 15 |
| deportes_previo | todas | 4788 | 98.29c | 98.42% | +0.13 pts | -0.21 a +0.47 | 85 |
| deportes_previo | tocadas | 3953 | 98.26c | 98.28% | +0.02 pts | -0.37 a +0.41 | 77 |
| otros_cierre | todas | 1545 | 98.92c | 99.48% | +0.57 pts | +0.21 a +0.93 | 8 |
| otros_cierre | tocadas | 964 | 98.73c | 99.17% | +0.44 pts | -0.13 a +1.01 | 8 |
| post_fin_95_97 | todas | 157 | 95.86c | 92.99% | -2.87 pts | -6.88 a +1.14 | 11 |
| post_fin_95_97 | tocadas | 138 | 95.89c | 92.03% | -3.86 pts | -8.40 a +0.67 | 11 |
| TOTAL | todas | 8957 | 98.47c | 98.78% | +0.30 pts | +0.08 a +0.52 | 119 |
| TOTAL | tocadas | 6709 | 98.35c | 98.48% | +0.13 pts | -0.15 a +0.42 | 111 |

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
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: FC Augsburg (-3.5)

## Veredicto

Aun no hay veredicto: van 177 operaciones cerradas en 21.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
