# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 20.0 de 28 | corridas: 478
- Capital inicial: $1,000.00 | valor actual: $1,027.09 | P&L: $+27.09 (+2.71%)
- Efectivo libre: $412.89 | en ordenes abiertas: $512.46 (10) | en posiciones: $102.25 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 786 colocadas, 172 llenadas, 424 tocadas sin llenarse (sorteo 30%), 180 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 49 | 99.00c | 100.00% | 92.7-100.0% | +1.00 pts | $+24.90 | 0.29 |
| deportes_previo | 69 | 98.11c | 98.42% | 92.2-99.7% | +0.30 pts | $+9.86 | 0.33 |
| otros_cierre | 38 | 98.97c | 100.00% | 90.8-100.0% | +1.03 pts | $+20.23 | 0.72 |
| post_fin_95_97 | 13 | 95.91c | 91.99% | 66.7-98.6% | -3.92 pts | $-27.39 | 0.41 |
| TOTAL | 169 | 98.40c | 98.73% | 95.8-99.7% | +0.34 pts | $+27.59 | 0.41 |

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
| $47.67 | 98.4c | 98.1c | otros_cierre |  | Will Jensen Huang say "Colette" or "Kress" during his GTC Washington, D.C. keyno |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 8247 | abiertas: 488 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2275 | 98.73c | 99.34% | +0.61 pts | +0.28 a +0.94 | 15 |
| cripto_cierre | tocadas | 1524 | 98.54c | 99.02% | +0.48 pts | -0.02 a +0.97 | 15 |
| deportes_previo | todas | 4344 | 98.29c | 98.45% | +0.16 pts | -0.20 a +0.51 | 76 |
| deportes_previo | tocadas | 3567 | 98.26c | 98.32% | +0.06 pts | -0.34 a +0.47 | 68 |
| otros_cierre | todas | 1472 | 98.90c | 99.46% | +0.55 pts | +0.18 a +0.93 | 8 |
| otros_cierre | tocadas | 925 | 98.72c | 99.14% | +0.42 pts | -0.18 a +1.01 | 8 |
| post_fin_95_97 | todas | 156 | 95.86c | 92.95% | -2.91 pts | -6.94 a +1.12 | 11 |
| post_fin_95_97 | tocadas | 137 | 95.89c | 91.97% | -3.92 pts | -8.49 a +0.65 | 11 |
| TOTAL | todas | 8247 | 98.47c | 98.77% | +0.29 pts | +0.06 a +0.53 | 110 |
| TOTAL | tocadas | 6153 | 98.34c | 98.47% | +0.13 pts | -0.17 a +0.43 | 102 |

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

Aun no hay veredicto: van 169 operaciones cerradas en 20.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
