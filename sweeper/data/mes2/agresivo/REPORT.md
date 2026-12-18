# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 7.7 de 28 | corridas: 179
- Capital inicial: $1,000.00 | valor actual: $865.86 | P&L: $-134.14 (-13.41%)
- Efectivo libre: $0.00 | en ordenes abiertas: $302.52 (6) | en posiciones: $563.79 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 257 colocadas, 76 llenadas, 83 tocadas sin llenarse (sorteo 30%), 92 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 16 | 99.00c | 93.06% | 71.7-98.9% | -5.94 pts | $-92.54 | 0.09 |
| deportes_previo | 31 | 97.52c | 96.07% | 83.8-99.4% | -1.45 pts | $-38.02 | 0.17 |
| otros_cierre | 19 | 99.78c | 100.00% | 83.2-100.0% | +0.22 pts | $+3.06 | 0.19 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 68 | 98.52c | 96.15% | 87.8-98.5% | -2.37 pts | $-133.69 | 0.16 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $86.13 | 99.7c | 99.4c | deportes_previo |  | Champion Christian College Tigers vs. Arkansas-Pine Bluff Golden Lions |
| $76.59 | 99.7c | 99.5c | otros_cierre |  | Will UMich Consumer Sentiment be below 44.0 in December? |
| $86.27 | 96.9c | 97.5c | deportes_previo |  | Spread: Al Faisaly Saudi Club (-2.5) |
| $35.00 | 97.8c | 99.1c | deportes_previo |  | Spread: Al Taawoun Saudi Club (-3.5) |
| $86.01 | 99.8c | 99.5c | cripto_cierre |  | Will the price of Bitcoin be less than $38,000 on December 18? |
| $6.28 | 99.9c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,000 on December 18? |
| $86.27 | 99.8c | 99.4c | cripto_cierre |  | Will the price of Bitcoin be between $38,000 and $40,000 on December 18? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 8846 | abiertas: 3142 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2506 | 98.87c | 98.60% | -0.27 pts | -0.72 a +0.19 | 35 |
| clima_cierre | tocadas | 2371 | 98.90c | 98.52% | -0.38 pts | -0.86 a +0.10 | 35 |
| cripto_cierre | todas | 1396 | 98.65c | 99.50% | +0.84 pts | +0.47 a +1.22 | 7 |
| cripto_cierre | tocadas | 1268 | 98.74c | 99.45% | +0.71 pts | +0.30 a +1.12 | 7 |
| deportes_previo | todas | 4157 | 97.92c | 96.99% | -0.93 pts | -1.44 a -0.41 | 126 |
| deportes_previo | tocadas | 4058 | 97.94c | 96.97% | -0.98 pts | -1.50 a -0.45 | 124 |
| otros_cierre | todas | 751 | 99.23c | 99.47% | +0.24 pts | -0.28 a +0.76 | 4 |
| otros_cierre | tocadas | 716 | 99.23c | 99.44% | +0.21 pts | -0.34 a +0.76 | 4 |
| post_fin_90_97 | todas | 36 | 93.99c | 94.44% | +0.46 pts | -7.12 a +8.03 | 2 |
| post_fin_90_97 | tocadas | 34 | 93.99c | 94.12% | +0.13 pts | -7.88 a +8.14 | 2 |
| TOTAL | todas | 8846 | 98.40c | 98.04% | -0.36 pts | -0.64 a -0.07 | 174 |
| TOTAL | tocadas | 8447 | 98.43c | 97.98% | -0.45 pts | -0.75 a -0.15 | 172 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-32.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $275 on December 17?
- 99.7c -> pago 0.0 | deportes_previo | tocada | Games Total: O/U 4.5
- 99.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Tel Aviv be 14°C on December 16?
- 99.4c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: AD Alcorcon (-3.5)
- 99.3c -> pago 0.0 | clima_cierre | tocada | Will the lowest temperature in Hong Kong be 19°C on December 17?
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)

## Veredicto

Aun no hay veredicto: van 68 operaciones cerradas en 7.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
