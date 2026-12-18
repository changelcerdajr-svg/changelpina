# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 7.8 de 28 | corridas: 181
- Capital inicial: $1,000.00 | valor actual: $869.82 | P&L: $-130.18 (-13.02%)
- Efectivo libre: $0.00 | en ordenes abiertas: $668.93 (10) | en posiciones: $201.50 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 264 colocadas, 77 llenadas, 85 tocadas sin llenarse (sorteo 30%), 92 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 19 | 99.08c | 93.80% | 75.4-99.1% | -5.28 pts | $-92.19 | 0.12 |
| deportes_previo | 33 | 97.50c | 96.26% | 84.7-99.5% | -1.24 pts | $-34.48 | 0.17 |
| otros_cierre | 20 | 99.78c | 100.00% | 83.9-100.0% | +0.22 pts | $+3.29 | 0.21 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 74 | 98.55c | 96.40% | 88.7-98.6% | -2.14 pts | $-129.56 | 0.17 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $86.13 | 99.7c | 99.4c | deportes_previo |  | Champion Christian College Tigers vs. Arkansas-Pine Bluff Golden Lions |
| $14.12 | 99.7c | 99.7c | deportes_previo |  | Piedmont Lions vs. Charleston Southern Buccaneers |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 8982 | abiertas: 3113 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2515 | 98.87c | 98.61% | -0.26 pts | -0.71 a +0.19 | 35 |
| clima_cierre | tocadas | 2379 | 98.90c | 98.53% | -0.37 pts | -0.85 a +0.10 | 35 |
| cripto_cierre | todas | 1480 | 98.65c | 99.53% | +0.87 pts | +0.52 a +1.23 | 7 |
| cripto_cierre | tocadas | 1351 | 98.73c | 99.48% | +0.75 pts | +0.36 a +1.13 | 7 |
| deportes_previo | todas | 4195 | 97.92c | 97.02% | -0.90 pts | -1.41 a -0.39 | 126 |
| deportes_previo | tocadas | 4095 | 97.95c | 97.00% | -0.95 pts | -1.47 a -0.43 | 124 |
| otros_cierre | todas | 755 | 99.23c | 99.47% | +0.24 pts | -0.28 a +0.76 | 4 |
| otros_cierre | tocadas | 720 | 99.23c | 99.44% | +0.21 pts | -0.33 a +0.76 | 4 |
| post_fin_90_97 | todas | 37 | 93.96c | 94.59% | +0.63 pts | -6.74 a +8.01 | 2 |
| post_fin_90_97 | tocadas | 35 | 93.96c | 94.29% | +0.33 pts | -7.46 a +8.12 | 2 |
| TOTAL | todas | 8982 | 98.40c | 98.07% | -0.33 pts | -0.61 a -0.05 | 174 |
| TOTAL | tocadas | 8580 | 98.43c | 98.01% | -0.42 pts | -0.71 a -0.13 | 172 |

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

Aun no hay veredicto: van 74 operaciones cerradas en 7.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
