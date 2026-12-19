# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 8.9 de 28 | corridas: 213
- Capital inicial: $1,000.00 | valor actual: $726.80 | P&L: $-273.20 (-27.32%)
- Efectivo libre: $0.00 | en ordenes abiertas: $436.21 (9) | en posiciones: $290.50 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 336 colocadas, 105 llenadas, 115 tocadas sin llenarse (sorteo 30%), 107 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 29 | 99.04c | 91.72% | 78.0-98.1% | -7.32 pts | $-168.98 | 0.10 |
| deportes_previo | 44 | 97.46c | 94.57% | 84.9-98.7% | -2.89 pts | $-102.29 | 0.18 |
| otros_cierre | 24 | 99.77c | 100.00% | 86.2-100.0% | +0.23 pts | $+4.17 | 0.32 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 99 | 98.49c | 94.95% | 88.7-97.8% | -3.54 pts | $-273.29 | 0.19 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-88.52 | 97.3c | 0.0 | deportes_previo | Spread: Barletta Calcio (-2.5) |
| $-80.44 | 96.9c | 0.0 | cripto_cierre | Bitcoin Up or Down - December 19, 12:30PM-12:45PM ET |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $35.82 | 99.7c | 99.2c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 18, 2026? |
| $26.52 | 94.6c | 97.5c | post_fin_90_97 |  | Will the highest temperature in Houston be between 60°F and 61°F on December 19? |
| $80.37 | 97.9c | 98.5c | deportes_previo |  | Eastern Michigan Eagles vs. Louisville Cardinals |
| $49.10 | 99.7c | 98.7c | deportes_previo |  | Texas State Bobcats vs. Arkansas-Pine Bluff Golden Lions (W) |
| $72.60 | 96.0c | 96.0c | deportes_previo |  | Colorado Buffaloes vs. Purdue Boilermakers: O/U 114.5 |
| $26.08 | 99.7c | 97.9c | otros_cierre |  | Will the next Claude Sonnet model (5.6+) be released on December 19, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 11135 | abiertas: 2619 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2990 | 98.89c | 98.60% | -0.30 pts | -0.71 a +0.12 | 42 |
| clima_cierre | tocadas | 2822 | 98.92c | 98.51% | -0.41 pts | -0.85 a +0.03 | 42 |
| cripto_cierre | todas | 1685 | 98.63c | 99.05% | +0.42 pts | -0.04 a +0.89 | 16 |
| cripto_cierre | tocadas | 1525 | 98.72c | 98.95% | +0.23 pts | -0.28 a +0.74 | 16 |
| deportes_previo | todas | 5213 | 97.95c | 97.14% | -0.81 pts | -1.26 a -0.36 | 150 |
| deportes_previo | tocadas | 5083 | 97.98c | 97.13% | -0.85 pts | -1.31 a -0.39 | 147 |
| otros_cierre | todas | 1202 | 99.15c | 98.67% | -0.48 pts | -1.12 a +0.17 | 16 |
| otros_cierre | tocadas | 1154 | 99.14c | 98.61% | -0.53 pts | -1.20 a +0.14 | 16 |
| post_fin_90_97 | todas | 45 | 93.94c | 95.56% | +1.62 pts | -4.47 a +7.70 | 2 |
| post_fin_90_97 | tocadas | 43 | 93.94c | 95.35% | +1.41 pts | -4.95 a +7.78 | 2 |
| TOTAL | todas | 11135 | 98.42c | 97.98% | -0.44 pts | -0.70 a -0.18 | 226 |
| TOTAL | tocadas | 10627 | 98.45c | 97.91% | -0.53 pts | -0.80 a -0.26 | 223 |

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

Aun no hay veredicto: van 99 operaciones cerradas en 8.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
