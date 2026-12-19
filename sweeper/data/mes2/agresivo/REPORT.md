# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 8.4 de 28 | corridas: 197
- Capital inicial: $1,000.00 | valor actual: $882.17 | P&L: $-117.83 (-11.78%)
- Efectivo libre: $1.21 | en ordenes abiertas: $735.04 (12) | en posiciones: $146.12 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 301 colocadas, 91 llenadas, 99 tocadas sin llenarse (sorteo 30%), 99 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 24 | 99.10c | 94.87% | 79.8-99.3% | -4.23 pts | $-89.29 | 0.10 |
| deportes_previo | 38 | 97.52c | 96.69% | 86.5-99.5% | -0.83 pts | $-26.33 | 0.18 |
| otros_cierre | 24 | 99.77c | 100.00% | 86.2-100.0% | +0.23 pts | $+4.17 | 0.32 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 88 | 98.59c | 96.93% | 90.5-98.8% | -1.65 pts | $-117.63 | 0.20 |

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
| $88.03 | 96.9c | 96.9c | deportes_previo |  | Spread: Melbourne Victory FC (-2.5) |
| $22.27 | 98.9c | 98.9c | cripto_cierre |  | Dogecoin Up or Down - December 19, 12:00AM-4:00AM ET |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 10110 | abiertas: 2852 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2771 | 98.88c | 98.63% | -0.25 pts | -0.68 a +0.17 | 38 |
| clima_cierre | tocadas | 2611 | 98.91c | 98.54% | -0.37 pts | -0.82 a +0.08 | 38 |
| cripto_cierre | todas | 1554 | 98.64c | 99.49% | +0.84 pts | +0.48 a +1.20 | 8 |
| cripto_cierre | tocadas | 1402 | 98.74c | 99.43% | +0.69 pts | +0.30 a +1.09 | 8 |
| deportes_previo | todas | 4595 | 97.92c | 97.02% | -0.90 pts | -1.39 a -0.41 | 138 |
| deportes_previo | tocadas | 4481 | 97.94c | 96.99% | -0.96 pts | -1.45 a -0.46 | 136 |
| otros_cierre | todas | 1152 | 99.14c | 98.61% | -0.53 pts | -1.20 a +0.15 | 16 |
| otros_cierre | tocadas | 1107 | 99.13c | 98.55% | -0.58 pts | -1.28 a +0.12 | 16 |
| post_fin_90_97 | todas | 38 | 93.99c | 94.74% | +0.75 pts | -6.43 a +7.93 | 2 |
| post_fin_90_97 | tocadas | 36 | 93.99c | 94.44% | +0.46 pts | -7.12 a +8.03 | 2 |
| TOTAL | todas | 10110 | 98.42c | 98.01% | -0.41 pts | -0.68 a -0.14 | 202 |
| TOTAL | tocadas | 9637 | 98.44c | 97.94% | -0.51 pts | -0.79 a -0.23 | 200 |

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

Aun no hay veredicto: van 88 operaciones cerradas en 8.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
