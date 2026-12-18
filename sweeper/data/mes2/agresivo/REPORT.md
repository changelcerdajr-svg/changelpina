# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 7.9 de 28 | corridas: 184
- Capital inicial: $1,000.00 | valor actual: $871.93 | P&L: $-128.07 (-12.81%)
- Efectivo libre: $0.00 | en ordenes abiertas: $724.63 (10) | en posiciones: $147.32 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 275 colocadas, 82 llenadas, 88 tocadas sin llenarse (sorteo 30%), 95 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 22 | 99.12c | 94.43% | 78.2-99.2% | -4.70 pts | $-91.23 | 0.11 |
| deportes_previo | 34 | 97.58c | 96.38% | 85.1-99.5% | -1.19 pts | $-34.22 | 0.19 |
| otros_cierre | 21 | 99.77c | 100.00% | 84.5-100.0% | +0.23 pts | $+3.59 | 0.34 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 79 | 98.61c | 96.63% | 89.4-98.7% | -1.99 pts | $-128.05 | 0.21 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $14.12 | 99.7c | 99.5c | deportes_previo |  | Piedmont Lions vs. Charleston Southern Buccaneers |
| $86.98 | 99.7c | 99.7c | otros_cierre |  | Will Apple (AAPL) finish week of December 14 above $345? |
| $46.22 | 99.8c | 99.8c | otros_cierre |  | Will Apple (AAPL) finish week of December 14 above $365? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 9137 | abiertas: 3111 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2566 | 98.87c | 98.60% | -0.28 pts | -0.72 a +0.17 | 36 |
| clima_cierre | tocadas | 2428 | 98.90c | 98.52% | -0.39 pts | -0.86 a +0.09 | 36 |
| cripto_cierre | todas | 1483 | 98.65c | 99.53% | +0.88 pts | +0.53 a +1.23 | 7 |
| cripto_cierre | tocadas | 1354 | 98.73c | 99.48% | +0.75 pts | +0.37 a +1.14 | 7 |
| deportes_previo | todas | 4263 | 97.93c | 97.00% | -0.93 pts | -1.44 a -0.42 | 129 |
| deportes_previo | tocadas | 4160 | 97.95c | 96.97% | -0.98 pts | -1.50 a -0.46 | 127 |
| otros_cierre | todas | 787 | 99.23c | 99.36% | +0.14 pts | -0.41 a +0.69 | 5 |
| otros_cierre | tocadas | 747 | 99.23c | 99.33% | +0.10 pts | -0.48 a +0.69 | 5 |
| post_fin_90_97 | todas | 38 | 93.99c | 94.74% | +0.75 pts | -6.43 a +7.93 | 2 |
| post_fin_90_97 | tocadas | 36 | 93.99c | 94.44% | +0.46 pts | -7.12 a +8.03 | 2 |
| TOTAL | todas | 9137 | 98.41c | 98.05% | -0.35 pts | -0.64 a -0.07 | 179 |
| TOTAL | tocadas | 8725 | 98.43c | 97.98% | -0.45 pts | -0.74 a -0.16 | 177 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-32.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $275 on December 17?
- 99.7c -> pago 0.0 | deportes_previo | tocada | Games Total: O/U 4.5
- 99.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Tel Aviv be 14°C on December 16?
- 99.4c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: AD Alcorcon (-3.5)
- 99.3c -> pago 0.0 | clima_cierre | tocada | Will the lowest temperature in Hong Kong be 19°C on December 17?
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)

## Veredicto

Aun no hay veredicto: van 79 operaciones cerradas en 7.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
