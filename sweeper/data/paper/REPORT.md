# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 19.8 de 28 | corridas: 473
- Capital inicial: $1,000.00 | valor actual: $1,023.56 | P&L: $+23.56 (+2.36%)
- Efectivo libre: $411.50 | en ordenes abiertas: $409.24 (8) | en posiciones: $204.56 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 779 colocadas, 172 llenadas, 420 tocadas sin llenarse (sorteo 30%), 179 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 49 | 99.00c | 100.00% | 92.7-100.0% | +1.00 pts | $+24.90 | 0.29 |
| deportes_previo | 67 | 98.12c | 98.37% | 92.0-99.7% | +0.24 pts | $+7.56 | 0.33 |
| otros_cierre | 38 | 98.97c | 100.00% | 90.8-100.0% | +1.03 pts | $+20.23 | 0.72 |
| post_fin_95_97 | 13 | 95.91c | 91.99% | 66.7-98.6% | -3.92 pts | $-27.39 | 0.41 |
| TOTAL | 167 | 98.40c | 98.72% | 95.7-99.7% | +0.31 pts | $+25.29 | 0.41 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.16 | 97.7c | 98.9c | deportes_previo |  | Spread: Finland (-2.5) |
| $51.15 | 97.9c | 94.8c | deportes_previo |  | Spread: Ironi Tiberias (-3.5) |
| $7.39 | 98.8c | 98.2c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $47.19 | 98.6c | 97.2c | otros_cierre |  | Will Jensen Huang say "Blackwell" during his GTC Washington, D.C. keynote? |
| $47.67 | 98.4c | 98.4c | otros_cierre |  | Will Jensen Huang say "Colette" or "Kress" during his GTC Washington, D.C. keyno |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 8089 | abiertas: 581 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2267 | 98.73c | 99.34% | +0.60 pts | +0.27 a +0.94 | 15 |
| cripto_cierre | tocadas | 1520 | 98.54c | 99.01% | +0.47 pts | -0.02 a +0.97 | 15 |
| deportes_previo | todas | 4211 | 98.29c | 98.47% | +0.18 pts | -0.18 a +0.54 | 73 |
| deportes_previo | tocadas | 3467 | 98.26c | 98.36% | +0.10 pts | -0.31 a +0.50 | 65 |
| otros_cierre | todas | 1455 | 98.90c | 99.45% | +0.55 pts | +0.17 a +0.93 | 8 |
| otros_cierre | tocadas | 916 | 98.72c | 99.13% | +0.41 pts | -0.20 a +1.01 | 8 |
| post_fin_95_97 | todas | 156 | 95.86c | 92.95% | -2.91 pts | -6.94 a +1.12 | 11 |
| post_fin_95_97 | tocadas | 137 | 95.89c | 91.97% | -3.92 pts | -8.49 a +0.65 | 11 |
| TOTAL | todas | 8089 | 98.48c | 98.78% | +0.30 pts | +0.07 a +0.54 | 107 |
| TOTAL | tocadas | 6040 | 98.35c | 98.49% | +0.15 pts | -0.15 a +0.45 | 99 |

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

Aun no hay veredicto: van 167 operaciones cerradas en 19.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
