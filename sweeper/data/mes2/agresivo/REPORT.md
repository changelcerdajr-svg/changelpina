# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 9.3 de 28 | corridas: 222
- Capital inicial: $1,000.00 | valor actual: $733.25 | P&L: $-266.75 (-26.67%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $390.12 (8) | en posiciones: $342.03 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 351 colocadas, 112 llenadas, 122 tocadas sin llenarse (sorteo 30%), 109 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 29 | 99.04c | 91.72% | 78.0-98.1% | -7.32 pts | $-168.98 | 0.10 |
| deportes_previo | 50 | 97.52c | 95.00% | 86.5-98.9% | -2.52 pts | $-96.84 | 0.18 |
| otros_cierre | 24 | 99.77c | 100.00% | 86.2-100.0% | +0.23 pts | $+4.17 | 0.32 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 105 | 98.47c | 95.14% | 89.3-97.9% | -3.34 pts | $-267.84 | 0.19 |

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
| $57.37 | 97.7c | 100.0c | deportes_previo |  | Baylor Bears vs. Washington Huskies: O/U 121.5 |
| $26.08 | 99.7c | 97.9c | otros_cierre |  | Will the next Claude Sonnet model (5.6+) be released on December 19, 2026? |
| $73.16 | 99.7c | 99.5c | deportes_previo |  | Anthony Cacace vs. Nick Ball |
| $72.01 | 99.9c | 99.6c | deportes_previo |  | Henry Turner vs. Tyrone Mckenna |
| $51.06 | 99.8c | 99.8c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be less than 70m? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 11746 | abiertas: 2531 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 3138 | 98.90c | 98.63% | -0.27 pts | -0.67 a +0.13 | 43 |
| clima_cierre | tocadas | 2965 | 98.93c | 98.55% | -0.38 pts | -0.81 a +0.04 | 43 |
| cripto_cierre | todas | 1735 | 98.62c | 99.08% | +0.45 pts | +0.01 a +0.90 | 16 |
| cripto_cierre | tocadas | 1568 | 98.72c | 98.98% | +0.26 pts | -0.24 a +0.75 | 16 |
| deportes_previo | todas | 5620 | 97.93c | 97.19% | -0.74 pts | -1.17 a -0.31 | 159 |
| deportes_previo | tocadas | 5476 | 97.96c | 97.19% | -0.77 pts | -1.21 a -0.34 | 155 |
| otros_cierre | todas | 1205 | 99.15c | 98.67% | -0.48 pts | -1.12 a +0.17 | 16 |
| otros_cierre | tocadas | 1155 | 99.14c | 98.61% | -0.53 pts | -1.20 a +0.14 | 16 |
| post_fin_90_97 | todas | 48 | 93.90c | 95.83% | +1.93 pts | -3.78 a +7.65 | 2 |
| post_fin_90_97 | tocadas | 45 | 93.87c | 95.56% | +1.68 pts | -4.41 a +7.77 | 2 |
| TOTAL | todas | 11746 | 98.40c | 98.00% | -0.40 pts | -0.65 a -0.15 | 236 |
| TOTAL | tocadas | 11209 | 98.43c | 97.94% | -0.49 pts | -0.75 a -0.23 | 232 |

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

Aun no hay veredicto: van 105 operaciones cerradas en 9.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
