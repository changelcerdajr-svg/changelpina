# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 8.7 de 28 | corridas: 206
- Capital inicial: $1,000.00 | valor actual: $803.72 | P&L: $-196.28 (-19.63%)
- Efectivo libre: $0.00 | en ordenes abiertas: $531.97 (8) | en posiciones: $271.58 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 322 colocadas, 100 llenadas, 108 tocadas sin llenarse (sorteo 30%), 106 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 25 | 99.10c | 94.92% | 80.5-99.3% | -4.17 pts | $-89.04 | 0.10 |
| deportes_previo | 42 | 97.43c | 94.30% | 84.2-98.7% | -3.13 pts | $-105.39 | 0.18 |
| otros_cierre | 24 | 99.77c | 100.00% | 86.2-100.0% | +0.23 pts | $+4.17 | 0.32 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 93 | 98.50c | 95.84% | 89.5-98.3% | -2.66 pts | $-196.45 | 0.20 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-88.52 | 97.3c | 0.0 | deportes_previo | Spread: Barletta Calcio (-2.5) |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $35.82 | 99.7c | 99.2c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 18, 2026? |
| $26.52 | 94.6c | 97.4c | post_fin_90_97 |  | Will the highest temperature in Houston be between 60°F and 61°F on December 19? |
| $82.47 | 98.4c | 98.4c | deportes_previo |  | Spread: FC Crotone (-2.5) |
| $22.36 | 99.7c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $42,000 and $44,000 on December 19? |
| $15.29 | 99.7c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,400 on December 19? |
| $63.03 | 99.4c | 99.4c | cripto_cierre |  | Will the price of Bitcoin be between $44,000 and $46,000 on December 19? |
| $26.08 | 99.7c | 97.9c | otros_cierre |  | Will the next Claude Sonnet model (5.6+) be released on December 19, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 10753 | abiertas: 2662 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2926 | 98.89c | 98.56% | -0.32 pts | -0.75 a +0.10 | 42 |
| clima_cierre | tocadas | 2760 | 98.92c | 98.48% | -0.44 pts | -0.89 a +0.01 | 42 |
| cripto_cierre | todas | 1596 | 98.63c | 99.31% | +0.68 pts | +0.27 a +1.08 | 11 |
| cripto_cierre | tocadas | 1439 | 98.73c | 99.24% | +0.51 pts | +0.06 a +0.96 | 11 |
| deportes_previo | todas | 4997 | 97.95c | 97.12% | -0.83 pts | -1.29 a -0.37 | 145 |
| deportes_previo | tocadas | 4872 | 97.97c | 97.11% | -0.87 pts | -1.33 a -0.40 | 142 |
| otros_cierre | todas | 1194 | 99.15c | 98.66% | -0.49 pts | -1.14 a +0.16 | 16 |
| otros_cierre | tocadas | 1147 | 99.14c | 98.61% | -0.54 pts | -1.21 a +0.14 | 16 |
| post_fin_90_97 | todas | 40 | 94.08c | 95.00% | +0.92 pts | -5.90 a +7.75 | 2 |
| post_fin_90_97 | tocadas | 38 | 94.08c | 94.74% | +0.66 pts | -6.52 a +7.83 | 2 |
| TOTAL | todas | 10753 | 98.42c | 98.00% | -0.42 pts | -0.68 a -0.16 | 216 |
| TOTAL | tocadas | 10256 | 98.45c | 97.93% | -0.52 pts | -0.79 a -0.24 | 213 |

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

Aun no hay veredicto: van 93 operaciones cerradas en 8.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
