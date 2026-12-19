# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 8.5 de 28 | corridas: 202
- Capital inicial: $1,000.00 | valor actual: $884.72 | P&L: $-115.28 (-11.53%)
- Efectivo libre: $1.12 | en ordenes abiertas: $634.09 (10) | en posiciones: $250.22 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 309 colocadas, 95 llenadas, 102 tocadas sin llenarse (sorteo 30%), 102 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 25 | 99.10c | 94.92% | 80.5-99.3% | -4.17 pts | $-89.04 | 0.10 |
| deportes_previo | 39 | 97.50c | 96.79% | 86.8-99.5% | -0.71 pts | $-23.51 | 0.18 |
| otros_cierre | 24 | 99.77c | 100.00% | 86.2-100.0% | +0.23 pts | $+4.17 | 0.32 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 90 | 98.57c | 96.98% | 90.7-98.9% | -1.58 pts | $-114.57 | 0.20 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $35.82 | 99.7c | 99.2c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 18, 2026? |
| $88.22 | 97.8c | 97.8c | deportes_previo |  | Spread: Batman Petrolspor (-3.5) |
| $88.52 | 97.3c | 96.7c | deportes_previo |  | Spread: Barletta Calcio (-2.5) |
| $22.36 | 99.7c | 99.7c | cripto_cierre |  | Will the price of Bitcoin be between $42,000 and $44,000 on December 19? |
| $15.29 | 99.7c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,400 on December 19? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 10354 | abiertas: 2853 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2803 | 98.89c | 98.61% | -0.28 pts | -0.70 a +0.15 | 39 |
| clima_cierre | tocadas | 2641 | 98.92c | 98.52% | -0.39 pts | -0.85 a +0.06 | 39 |
| cripto_cierre | todas | 1568 | 98.64c | 99.43% | +0.78 pts | +0.41 a +1.16 | 9 |
| cripto_cierre | tocadas | 1414 | 98.74c | 99.36% | +0.63 pts | +0.21 a +1.04 | 9 |
| deportes_previo | todas | 4792 | 97.94c | 97.10% | -0.84 pts | -1.31 a -0.37 | 140 |
| deportes_previo | tocadas | 4674 | 97.96c | 97.07% | -0.89 pts | -1.37 a -0.41 | 138 |
| otros_cierre | todas | 1153 | 99.14c | 98.61% | -0.52 pts | -1.20 a +0.15 | 16 |
| otros_cierre | tocadas | 1108 | 99.13c | 98.56% | -0.58 pts | -1.28 a +0.12 | 16 |
| post_fin_90_97 | todas | 38 | 93.99c | 94.74% | +0.75 pts | -6.43 a +7.93 | 2 |
| post_fin_90_97 | tocadas | 36 | 93.99c | 94.44% | +0.46 pts | -7.12 a +8.03 | 2 |
| TOTAL | todas | 10354 | 98.42c | 98.02% | -0.40 pts | -0.67 a -0.13 | 206 |
| TOTAL | tocadas | 9873 | 98.45c | 97.94% | -0.50 pts | -0.78 a -0.22 | 204 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-32.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $275 on December 17?
- 99.7c -> pago 0.0 | deportes_previo | tocada | Games Total: O/U 4.5
- 99.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Tel Aviv be 14°C on December 16?
- 99.4c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 99.4c -> pago 0.0 | otros_cierre | tocada | Will NVIDIA (NVDA) close at $140-$145 on the final day of trading of the week of Dec 14 – 
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: AD Alcorcon (-3.5)
- 99.3c -> pago 0.0 | clima_cierre | tocada | Will the lowest temperature in Hong Kong be 19°C on December 17?

## Veredicto

Aun no hay veredicto: van 90 operaciones cerradas en 8.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
