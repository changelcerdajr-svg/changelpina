# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 8.1 de 28 | corridas: 190
- Capital inicial: $1,000.00 | valor actual: $867.35 | P&L: $-132.65 (-13.26%)
- Efectivo libre: $0.00 | en ordenes abiertas: $604.23 (9) | en posiciones: $270.06 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 285 colocadas, 88 llenadas, 92 tocadas sin llenarse (sorteo 30%), 96 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 24 | 99.10c | 94.87% | 79.8-99.3% | -4.23 pts | $-89.29 | 0.10 |
| deportes_previo | 35 | 97.59c | 96.40% | 85.5-99.5% | -1.19 pts | $-34.18 | 0.19 |
| otros_cierre | 23 | 99.77c | 100.00% | 85.7-100.0% | +0.23 pts | $+3.95 | 0.32 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 84 | 98.64c | 96.79% | 90.0-98.8% | -1.86 pts | $-125.71 | 0.20 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $73.28 | 96.6c | 89.1c | deportes_previo |  | Evansville Purple Aces vs. Drake Bulldogs (W) |
| $86.77 | 97.3c | 97.3c | deportes_previo |  | Spread: Auckland FC (-2.5) |
| $74.19 | 99.7c | 98.5c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 18, 2026? |
| $35.82 | 99.7c | 98.7c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 18, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 9674 | abiertas: 2814 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2662 | 98.88c | 98.61% | -0.27 pts | -0.71 a +0.17 | 37 |
| clima_cierre | tocadas | 2510 | 98.91c | 98.53% | -0.39 pts | -0.85 a +0.08 | 37 |
| cripto_cierre | todas | 1510 | 98.64c | 99.54% | +0.89 pts | +0.55 a +1.24 | 7 |
| cripto_cierre | tocadas | 1366 | 98.73c | 99.49% | +0.76 pts | +0.38 a +1.14 | 7 |
| deportes_previo | todas | 4344 | 97.94c | 97.03% | -0.91 pts | -1.41 a -0.41 | 130 |
| deportes_previo | tocadas | 4234 | 97.96c | 97.00% | -0.96 pts | -1.47 a -0.45 | 128 |
| otros_cierre | todas | 1120 | 99.14c | 98.66% | -0.48 pts | -1.15 a +0.19 | 15 |
| otros_cierre | tocadas | 1078 | 99.13c | 98.61% | -0.53 pts | -1.22 a +0.17 | 15 |
| post_fin_90_97 | todas | 38 | 93.99c | 94.74% | +0.75 pts | -6.43 a +7.93 | 2 |
| post_fin_90_97 | tocadas | 36 | 93.99c | 94.44% | +0.46 pts | -7.12 a +8.03 | 2 |
| TOTAL | todas | 9674 | 98.43c | 98.04% | -0.39 pts | -0.67 a -0.12 | 191 |
| TOTAL | tocadas | 9224 | 98.46c | 97.96% | -0.49 pts | -0.78 a -0.21 | 189 |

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

Aun no hay veredicto: van 84 operaciones cerradas en 8.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
