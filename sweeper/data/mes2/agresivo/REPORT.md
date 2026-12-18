# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 7.9 de 28 | corridas: 183
- Capital inicial: $1,000.00 | valor actual: $870.40 | P&L: $-129.60 (-12.96%)
- Efectivo libre: $0.00 | en ordenes abiertas: $348.38 (5) | en posiciones: $522.05 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 269 colocadas, 82 llenadas, 87 tocadas sin llenarse (sorteo 30%), 95 expiradas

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
| $101.25 | 99.7c | 100.0c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $86.13 | 99.7c | 99.4c | deportes_previo |  | Champion Christian College Tigers vs. Arkansas-Pine Bluff Golden Lions |
| $14.12 | 99.7c | 99.5c | deportes_previo |  | Piedmont Lions vs. Charleston Southern Buccaneers |
| $86.98 | 99.7c | 99.7c | otros_cierre |  | Will Apple (AAPL) finish week of December 14 above $345? |
| $46.22 | 99.8c | 99.8c | otros_cierre |  | Will Apple (AAPL) finish week of December 14 above $365? |
| $87.04 | 99.9c | 99.9c | cripto_cierre |  | Palantir (PLTR) Up or Down on December 18? |
| $87.04 | 99.4c | 99.4c | cripto_cierre |  | Solana Up or Down - December 18, 12:00PM-4:00PM ET |
| $13.27 | 97.5c | 97.5c | cripto_cierre |  | XRP Up or Down - December 18, 12:00PM-4:00PM ET |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 9043 | abiertas: 3181 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2534 | 98.87c | 98.58% | -0.29 pts | -0.75 a +0.16 | 36 |
| clima_cierre | tocadas | 2397 | 98.90c | 98.50% | -0.41 pts | -0.89 a +0.07 | 36 |
| cripto_cierre | todas | 1483 | 98.65c | 99.53% | +0.88 pts | +0.53 a +1.23 | 7 |
| cripto_cierre | tocadas | 1354 | 98.73c | 99.48% | +0.75 pts | +0.37 a +1.14 | 7 |
| deportes_previo | todas | 4228 | 97.93c | 96.97% | -0.95 pts | -1.47 a -0.44 | 129 |
| deportes_previo | tocadas | 4126 | 97.95c | 96.95% | -1.01 pts | -1.53 a -0.48 | 127 |
| otros_cierre | todas | 760 | 99.23c | 99.34% | +0.12 pts | -0.46 a +0.69 | 5 |
| otros_cierre | tocadas | 723 | 99.23c | 99.31% | +0.08 pts | -0.52 a +0.68 | 5 |
| post_fin_90_97 | todas | 38 | 93.99c | 94.74% | +0.75 pts | -6.43 a +7.93 | 2 |
| post_fin_90_97 | tocadas | 36 | 93.99c | 94.44% | +0.46 pts | -7.12 a +8.03 | 2 |
| TOTAL | todas | 9043 | 98.40c | 98.03% | -0.37 pts | -0.65 a -0.09 | 179 |
| TOTAL | tocadas | 8636 | 98.43c | 97.96% | -0.47 pts | -0.76 a -0.17 | 177 |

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

Aun no hay veredicto: van 74 operaciones cerradas en 7.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
