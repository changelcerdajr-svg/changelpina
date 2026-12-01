# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 19.7 de 28 | corridas: 471
- Capital inicial: $1,000.00 | valor actual: $1,022.46 | P&L: $+22.46 (+2.25%)
- Efectivo libre: $411.95 | en ordenes abiertas: $354.29 (7) | en posiciones: $256.87 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 775 colocadas, 171 llenadas, 420 tocadas sin llenarse (sorteo 30%), 177 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 48 | 98.99c | 100.00% | 92.6-100.0% | +1.01 pts | $+24.64 | 0.29 |
| deportes_previo | 67 | 98.12c | 98.37% | 92.0-99.7% | +0.24 pts | $+7.56 | 0.33 |
| otros_cierre | 38 | 98.97c | 100.00% | 90.8-100.0% | +1.03 pts | $+20.23 | 0.72 |
| post_fin_95_97 | 12 | 95.89c | 91.36% | 64.6-98.5% | -4.53 pts | $-29.32 | 0.33 |
| TOTAL | 165 | 98.41c | 98.70% | 95.7-99.7% | +0.29 pts | $+23.11 | 0.40 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $48.82 | 96.2c | 97.8c | post_fin_95_97 |  | Will 7+ ships transit the Strait of Hormuz on any day week of November 23? |
| $51.16 | 97.7c | 98.1c | deportes_previo |  | Spread: Finland (-2.5) |
| $51.16 | 99.5c | 99.6c | cripto_cierre |  | Will the price of Bitcoin be between $54,000 and $56,000 on December 1? |
| $51.15 | 97.9c | 97.9c | deportes_previo |  | Spread: Ironi Tiberias (-3.5) |
| $7.39 | 98.8c | 98.2c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $47.19 | 98.6c | 95.2c | otros_cierre |  | Will Jensen Huang say "Blackwell" during his GTC Washington, D.C. keynote? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7978 | abiertas: 604 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2198 | 98.73c | 99.32% | +0.59 pts | +0.25 a +0.93 | 15 |
| cripto_cierre | tocadas | 1483 | 98.54c | 98.99% | +0.45 pts | -0.06 a +0.96 | 15 |
| deportes_previo | todas | 4194 | 98.29c | 98.46% | +0.17 pts | -0.19 a +0.53 | 73 |
| deportes_previo | tocadas | 3457 | 98.26c | 98.35% | +0.09 pts | -0.32 a +0.50 | 65 |
| otros_cierre | todas | 1431 | 98.91c | 99.51% | +0.60 pts | +0.24 a +0.97 | 7 |
| otros_cierre | tocadas | 899 | 98.72c | 99.22% | +0.50 pts | -0.08 a +1.07 | 7 |
| post_fin_95_97 | todas | 155 | 95.86c | 92.90% | -2.95 pts | -7.01 a +1.10 | 11 |
| post_fin_95_97 | tocadas | 136 | 95.89c | 91.91% | -3.98 pts | -8.58 a +0.62 | 11 |
| TOTAL | todas | 7978 | 98.47c | 98.78% | +0.30 pts | +0.07 a +0.54 | 106 |
| TOTAL | tocadas | 5975 | 98.34c | 98.49% | +0.15 pts | -0.15 a +0.45 | 98 |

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

Aun no hay veredicto: van 165 operaciones cerradas en 19.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
