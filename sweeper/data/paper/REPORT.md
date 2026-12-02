# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 20.9 de 28 | corridas: 499
- Capital inicial: $1,000.00 | valor actual: $1,026.87 | P&L: $+26.87 (+2.69%)
- Efectivo libre: $416.87 | en ordenes abiertas: $359.36 (7) | en posiciones: $251.78 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 811 colocadas, 177 llenadas, 439 tocadas sin llenarse (sorteo 30%), 188 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 51 | 99.03c | 100.00% | 93.0-100.0% | +0.97 pts | $+25.31 | 0.29 |
| deportes_previo | 69 | 98.11c | 98.42% | 92.2-99.7% | +0.30 pts | $+9.86 | 0.33 |
| otros_cierre | 38 | 98.97c | 100.00% | 90.8-100.0% | +1.03 pts | $+20.23 | 0.72 |
| post_fin_95_97 | 13 | 95.91c | 91.99% | 66.7-98.6% | -3.92 pts | $-27.39 | 0.41 |
| TOTAL | 171 | 98.41c | 98.75% | 95.8-99.7% | +0.34 pts | $+28.01 | 0.41 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $7.39 | 98.8c | 98.2c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $47.19 | 98.6c | 98.0c | otros_cierre |  | Will Jensen Huang say "Blackwell" during his GTC Washington, D.C. keynote? |
| $47.67 | 98.4c | 97.5c | otros_cierre |  | Will Jensen Huang say "Colette" or "Kress" during his GTC Washington, D.C. keyno |
| $51.32 | 99.5c | 99.0c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $51.33 | 97.0c | 97.2c | deportes_previo |  | Spread: Sumqayit FK (-1.5) |
| $46.88 | 98.7c | 98.3c | deportes_previo |  | Spread: CA Nacional Potosí (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 8570 | abiertas: 524 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2403 | 98.73c | 99.38% | +0.64 pts | +0.33 a +0.96 | 15 |
| cripto_cierre | tocadas | 1606 | 98.54c | 99.07% | +0.52 pts | +0.05 a +0.99 | 15 |
| deportes_previo | todas | 4474 | 98.28c | 98.42% | +0.14 pts | -0.21 a +0.49 | 80 |
| deportes_previo | tocadas | 3679 | 98.25c | 98.29% | +0.04 pts | -0.37 a +0.44 | 72 |
| otros_cierre | todas | 1536 | 98.91c | 99.48% | +0.56 pts | +0.20 a +0.93 | 8 |
| otros_cierre | tocadas | 960 | 98.73c | 99.17% | +0.44 pts | -0.14 a +1.01 | 8 |
| post_fin_95_97 | todas | 157 | 95.86c | 92.99% | -2.87 pts | -6.88 a +1.14 | 11 |
| post_fin_95_97 | tocadas | 138 | 95.89c | 92.03% | -3.86 pts | -8.40 a +0.67 | 11 |
| TOTAL | todas | 8570 | 98.48c | 98.78% | +0.30 pts | +0.08 a +0.53 | 114 |
| TOTAL | tocadas | 6383 | 98.35c | 98.48% | +0.13 pts | -0.16 a +0.43 | 106 |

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

Aun no hay veredicto: van 171 operaciones cerradas en 20.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
