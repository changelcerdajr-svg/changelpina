# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 8.3 de 28 | corridas: 194
- Capital inicial: $1,000.00 | valor actual: $875.90 | P&L: $-124.10 (-12.41%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $611.35 (11) | en posiciones: $265.52 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 293 colocadas, 89 llenadas, 95 tocadas sin llenarse (sorteo 30%), 98 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 24 | 99.10c | 94.87% | 79.8-99.3% | -4.23 pts | $-89.29 | 0.10 |
| deportes_previo | 36 | 97.56c | 96.50% | 85.8-99.5% | -1.06 pts | $-31.60 | 0.19 |
| otros_cierre | 23 | 99.77c | 100.00% | 85.7-100.0% | +0.23 pts | $+3.95 | 0.32 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 85 | 98.62c | 96.83% | 90.1-98.8% | -1.80 pts | $-123.13 | 0.20 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $86.77 | 97.3c | 95.1c | deportes_previo |  | Spread: Auckland FC (-2.5) |
| $74.19 | 99.7c | 98.5c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 18, 2026? |
| $35.82 | 99.7c | 99.2c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 18, 2026? |
| $68.74 | 96.0c | 99.0c | deportes_previo |  | Spread: Avispa Fukuoka (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 10014 | abiertas: 2825 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2728 | 98.88c | 98.64% | -0.24 pts | -0.67 a +0.19 | 37 |
| clima_cierre | tocadas | 2569 | 98.91c | 98.56% | -0.35 pts | -0.81 a +0.10 | 37 |
| cripto_cierre | todas | 1548 | 98.65c | 99.48% | +0.83 pts | +0.48 a +1.19 | 8 |
| cripto_cierre | tocadas | 1398 | 98.74c | 99.43% | +0.69 pts | +0.29 a +1.08 | 8 |
| deportes_previo | todas | 4562 | 97.92c | 97.04% | -0.88 pts | -1.37 a -0.39 | 136 |
| deportes_previo | tocadas | 4448 | 97.95c | 97.01% | -0.94 pts | -1.43 a -0.44 | 134 |
| otros_cierre | todas | 1138 | 99.14c | 98.68% | -0.46 pts | -1.12 a +0.20 | 15 |
| otros_cierre | tocadas | 1094 | 99.14c | 98.63% | -0.51 pts | -1.19 a +0.18 | 15 |
| post_fin_90_97 | todas | 38 | 93.99c | 94.74% | +0.75 pts | -6.43 a +7.93 | 2 |
| post_fin_90_97 | tocadas | 36 | 93.99c | 94.44% | +0.46 pts | -7.12 a +8.03 | 2 |
| TOTAL | todas | 10014 | 98.42c | 98.03% | -0.39 pts | -0.66 a -0.12 | 198 |
| TOTAL | tocadas | 9545 | 98.44c | 97.96% | -0.49 pts | -0.77 a -0.21 | 196 |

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

Aun no hay veredicto: van 85 operaciones cerradas en 8.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
