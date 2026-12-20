# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 9.4 de 28 | corridas: 226
- Capital inicial: $1,000.00 | valor actual: $728.99 | P&L: $-271.01 (-27.10%)
- Efectivo libre: $0.00 | en ordenes abiertas: $310.62 (7) | en posiciones: $424.77 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 365 colocadas, 118 llenadas, 127 tocadas sin llenarse (sorteo 30%), 113 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 29 | 99.04c | 91.72% | 78.0-98.1% | -7.32 pts | $-168.98 | 0.10 |
| deportes_previo | 53 | 97.61c | 95.27% | 87.2-99.0% | -2.34 pts | $-95.20 | 0.19 |
| otros_cierre | 25 | 99.77c | 100.00% | 86.7-100.0% | +0.23 pts | $+4.25 | 0.34 |
| post_fin_90_97 | 3 | 94.54c | 83.70% | 20.8-93.9% | -10.85 pts | $-4.67 | 0.36 |
| TOTAL | 110 | 98.48c | 95.30% | 89.8-98.0% | -3.19 pts | $-264.61 | 0.20 |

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
| $73.38 | 97.9c | 95.2c | deportes_previo |  | Spread: Arema FC (-2.5) |
| $39.83 | 97.6c | 89.6c | deportes_previo |  | Arema FC vs. Persib Bandung: O/U 6.5 |
| $72.69 | 99.6c | 99.6c | cripto_cierre |  | Solana Up or Down - December 20, 4:00AM-4:05AM ET |
| $43.89 | 98.2c | 98.2c | cripto_cierre |  | XRP Up or Down - December 20, 4:00AM-4:05AM ET |
| $51.06 | 99.8c | 99.8c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be less than 70m? |
| $73.51 | 99.7c | 99.5c | otros_cierre |  | Will "Avengers: Doomsday" Opening Weekend Box Office be between 300m and 340m? |
| $34.57 | 99.2c | 97.0c | otros_cierre |  | Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 11920 | abiertas: 2530 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 3210 | 98.91c | 98.66% | -0.25 pts | -0.64 a +0.15 | 43 |
| clima_cierre | tocadas | 3034 | 98.94c | 98.58% | -0.36 pts | -0.77 a +0.06 | 43 |
| cripto_cierre | todas | 1761 | 98.63c | 99.09% | +0.46 pts | +0.02 a +0.91 | 16 |
| cripto_cierre | tocadas | 1592 | 98.73c | 98.99% | +0.27 pts | -0.22 a +0.75 | 16 |
| deportes_previo | todas | 5690 | 97.93c | 97.19% | -0.74 pts | -1.17 a -0.31 | 161 |
| deportes_previo | tocadas | 5546 | 97.95c | 97.19% | -0.77 pts | -1.20 a -0.33 | 157 |
| otros_cierre | todas | 1211 | 99.15c | 98.68% | -0.47 pts | -1.11 a +0.17 | 16 |
| otros_cierre | tocadas | 1160 | 99.14c | 98.62% | -0.52 pts | -1.19 a +0.15 | 16 |
| post_fin_90_97 | todas | 48 | 93.90c | 95.83% | +1.93 pts | -3.78 a +7.65 | 2 |
| post_fin_90_97 | tocadas | 45 | 93.87c | 95.56% | +1.68 pts | -4.41 a +7.77 | 2 |
| TOTAL | todas | 11920 | 98.40c | 98.01% | -0.39 pts | -0.64 a -0.14 | 238 |
| TOTAL | tocadas | 11377 | 98.43c | 97.95% | -0.48 pts | -0.74 a -0.22 | 234 |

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

Aun no hay veredicto: van 110 operaciones cerradas en 9.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
