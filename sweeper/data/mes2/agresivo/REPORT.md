# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 8.6 de 28 | corridas: 204
- Capital inicial: $1,000.00 | valor actual: $824.71 | P&L: $-175.29 (-17.53%)
- Efectivo libre: $0.00 | en ordenes abiertas: $610.80 (11) | en posiciones: $276.61 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 317 colocadas, 97 llenadas, 106 tocadas sin llenarse (sorteo 30%), 103 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 25 | 99.10c | 94.92% | 80.5-99.3% | -4.17 pts | $-89.04 | 0.10 |
| deportes_previo | 40 | 97.51c | 96.88% | 87.1-99.6% | -0.62 pts | $-21.52 | 0.18 |
| otros_cierre | 24 | 99.77c | 100.00% | 86.2-100.0% | +0.23 pts | $+4.17 | 0.32 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 91 | 98.56c | 97.02% | 90.8-98.9% | -1.54 pts | $-112.58 | 0.20 |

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
| $88.52 | 97.3c | 26.2c | deportes_previo |  | Spread: Barletta Calcio (-2.5) |
| $88.52 | 95.0c | 97.4c | deportes_previo |  | Spread: ASD Sorrento 1945 (-2.5) |
| $22.36 | 99.7c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $42,000 and $44,000 on December 19? |
| $15.29 | 99.7c | 99.6c | cripto_cierre |  | Will the price of Ethereum be above $1,400 on December 19? |
| $26.08 | 99.7c | 99.7c | otros_cierre |  | Will the next Claude Sonnet model (5.6+) be released on December 19, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 10417 | abiertas: 2875 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2803 | 98.89c | 98.61% | -0.28 pts | -0.70 a +0.15 | 39 |
| clima_cierre | tocadas | 2641 | 98.92c | 98.52% | -0.39 pts | -0.85 a +0.06 | 39 |
| cripto_cierre | todas | 1576 | 98.64c | 99.30% | +0.66 pts | +0.25 a +1.08 | 11 |
| cripto_cierre | tocadas | 1421 | 98.73c | 99.23% | +0.50 pts | +0.04 a +0.95 | 11 |
| deportes_previo | todas | 4847 | 97.94c | 97.05% | -0.89 pts | -1.36 a -0.41 | 144 |
| deportes_previo | tocadas | 4726 | 97.96c | 97.04% | -0.92 pts | -1.40 a -0.44 | 141 |
| otros_cierre | todas | 1153 | 99.14c | 98.61% | -0.52 pts | -1.20 a +0.15 | 16 |
| otros_cierre | tocadas | 1108 | 99.13c | 98.56% | -0.58 pts | -1.28 a +0.12 | 16 |
| post_fin_90_97 | todas | 38 | 93.99c | 94.74% | +0.75 pts | -6.43 a +7.93 | 2 |
| post_fin_90_97 | tocadas | 36 | 93.99c | 94.44% | +0.46 pts | -7.12 a +8.03 | 2 |
| TOTAL | todas | 10417 | 98.42c | 97.97% | -0.44 pts | -0.71 a -0.17 | 212 |
| TOTAL | tocadas | 9932 | 98.44c | 97.91% | -0.54 pts | -0.82 a -0.26 | 209 |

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

Aun no hay veredicto: van 91 operaciones cerradas en 8.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
