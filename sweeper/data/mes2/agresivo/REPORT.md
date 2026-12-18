# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 7.6 de 28 | corridas: 175
- Capital inicial: $1,000.00 | valor actual: $862.24 | P&L: $-137.76 (-13.78%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $251.29 (6) | en posiciones: $614.14 (9)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 255 colocadas, 76 llenadas, 82 tocadas sin llenarse (sorteo 30%), 91 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 16 | 99.00c | 93.06% | 71.7-98.9% | -5.94 pts | $-92.54 | 0.09 |
| deportes_previo | 30 | 97.50c | 95.99% | 83.3-99.4% | -1.52 pts | $-38.90 | 0.17 |
| otros_cierre | 19 | 99.78c | 100.00% | 83.2-100.0% | +0.22 pts | $+3.06 | 0.19 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 67 | 98.52c | 96.11% | 87.6-98.5% | -2.41 pts | $-134.56 | 0.16 |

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
| $86.13 | 99.7c | 98.5c | deportes_previo |  | Champion Christian College Tigers vs. Arkansas-Pine Bluff Golden Lions |
| $76.59 | 99.7c | 99.5c | otros_cierre |  | Will UMich Consumer Sentiment be below 44.0 in December? |
| $50.35 | 98.3c | 95.7c | deportes_previo |  | Spread: Hapoel Petah Tikva FC (-2.5) |
| $86.27 | 96.9c | 96.9c | deportes_previo |  | Spread: Al Faisaly Saudi Club (-2.5) |
| $35.00 | 97.8c | 97.8c | deportes_previo |  | Spread: Al Taawoun Saudi Club (-3.5) |
| $86.01 | 99.8c | 99.5c | cripto_cierre |  | Will the price of Bitcoin be less than $38,000 on December 18? |
| $6.28 | 99.9c | 99.9c | cripto_cierre |  | Will the price of Ethereum be above $1,000 on December 18? |
| $86.27 | 99.8c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $38,000 and $40,000 on December 18? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 8633 | abiertas: 2999 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2389 | 98.87c | 98.66% | -0.21 pts | -0.66 a +0.25 | 32 |
| clima_cierre | tocadas | 2260 | 98.89c | 98.58% | -0.31 pts | -0.79 a +0.17 | 32 |
| cripto_cierre | todas | 1370 | 98.66c | 99.49% | +0.83 pts | +0.45 a +1.21 | 7 |
| cripto_cierre | tocadas | 1246 | 98.75c | 99.44% | +0.69 pts | +0.27 a +1.10 | 7 |
| deportes_previo | todas | 4119 | 97.92c | 96.99% | -0.93 pts | -1.45 a -0.41 | 125 |
| deportes_previo | tocadas | 4025 | 97.95c | 96.97% | -0.98 pts | -1.50 a -0.45 | 123 |
| otros_cierre | todas | 725 | 99.21c | 99.45% | +0.24 pts | -0.30 a +0.78 | 4 |
| otros_cierre | tocadas | 690 | 99.22c | 99.42% | +0.20 pts | -0.36 a +0.77 | 4 |
| post_fin_90_97 | todas | 30 | 94.29c | 93.33% | -0.95 pts | -9.98 a +8.07 | 2 |
| post_fin_90_97 | tocadas | 28 | 94.31c | 92.86% | -1.45 pts | -11.10 a +8.20 | 2 |
| TOTAL | todas | 8633 | 98.40c | 98.04% | -0.35 pts | -0.64 a -0.07 | 170 |
| TOTAL | tocadas | 8249 | 98.42c | 97.98% | -0.45 pts | -0.75 a -0.15 | 168 |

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

Aun no hay veredicto: van 67 operaciones cerradas en 7.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
