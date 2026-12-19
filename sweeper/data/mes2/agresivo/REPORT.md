# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 8.0 de 28 | corridas: 186
- Capital inicial: $1,000.00 | valor actual: $871.31 | P&L: $-128.69 (-12.87%)
- Efectivo libre: $0.00 | en ordenes abiertas: $637.68 (10) | en posiciones: $234.67 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 279 colocadas, 85 llenadas, 89 tocadas sin llenarse (sorteo 30%), 95 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 22 | 99.12c | 94.43% | 78.2-99.2% | -4.70 pts | $-91.23 | 0.11 |
| deportes_previo | 35 | 97.59c | 96.40% | 85.5-99.5% | -1.19 pts | $-34.18 | 0.19 |
| otros_cierre | 23 | 99.77c | 100.00% | 85.7-100.0% | +0.23 pts | $+3.95 | 0.32 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 82 | 98.64c | 96.71% | 89.8-98.7% | -1.93 pts | $-127.65 | 0.20 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $87.20 | 97.9c | 97.9c | cripto_cierre |  | Dogecoin Up or Down - December 18, 6:00PM-6:05PM ET |
| $73.28 | 96.6c | 96.5c | deportes_previo |  | Evansville Purple Aces vs. Drake Bulldogs (W) |
| $74.19 | 99.7c | 98.4c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 18, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 9593 | abiertas: 2745 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2641 | 98.88c | 98.60% | -0.28 pts | -0.72 a +0.16 | 37 |
| clima_cierre | tocadas | 2495 | 98.91c | 98.52% | -0.39 pts | -0.86 a +0.07 | 37 |
| cripto_cierre | todas | 1498 | 98.65c | 99.53% | +0.89 pts | +0.54 a +1.23 | 7 |
| cripto_cierre | tocadas | 1365 | 98.73c | 99.49% | +0.76 pts | +0.38 a +1.14 | 7 |
| deportes_previo | todas | 4319 | 97.94c | 97.01% | -0.93 pts | -1.43 a -0.43 | 130 |
| deportes_previo | tocadas | 4215 | 97.97c | 96.99% | -0.98 pts | -1.49 a -0.47 | 128 |
| otros_cierre | todas | 1097 | 99.16c | 98.63% | -0.53 pts | -1.21 a +0.16 | 15 |
| otros_cierre | tocadas | 1055 | 99.16c | 98.58% | -0.58 pts | -1.29 a +0.13 | 15 |
| post_fin_90_97 | todas | 38 | 93.99c | 94.74% | +0.75 pts | -6.43 a +7.93 | 2 |
| post_fin_90_97 | tocadas | 36 | 93.99c | 94.44% | +0.46 pts | -7.12 a +8.03 | 2 |
| TOTAL | todas | 9593 | 98.43c | 98.02% | -0.41 pts | -0.69 a -0.14 | 191 |
| TOTAL | tocadas | 9166 | 98.46c | 97.95% | -0.51 pts | -0.80 a -0.22 | 189 |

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

Aun no hay veredicto: van 82 operaciones cerradas en 8.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
