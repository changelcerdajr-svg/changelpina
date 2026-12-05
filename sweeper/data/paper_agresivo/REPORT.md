# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 22.1 de 28 | corridas: 534
- Capital inicial: $1,000.00 | valor actual: $912.11 | P&L: $-87.89 (-8.79%)
- Efectivo libre: $0.72 | en ordenes abiertas: $698.48 (9) | en posiciones: $240.38 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1076 colocadas, 466 llenadas, 476 tocadas sin llenarse (sorteo 30%), 125 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 116 | 98.84c | 100.00% | 96.8-100.0% | +1.16 pts | $+89.91 | 0.15 |
| deportes_previo | 251 | 97.97c | 96.90% | 94.9-98.9% | -1.06 pts | $-202.84 | 0.23 |
| otros_cierre | 83 | 99.49c | 100.00% | 95.6-100.0% | +0.51 pts | $+28.34 | 0.89 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 462 | 98.41c | 98.23% | 97.2-99.4% | -0.18 pts | $-60.42 | 0.34 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-99.67 | 97.3c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |
| $-98.93 | 97.3c | 0.0 | deportes_previo | Spread: Kuwait (-2.5) |
| $-95.89 | 97.4c | 0.0 | deportes_previo | FC Schalke 04 vs. VfB Stuttgart: Neither team to score first? |
| $-95.66 | 97.6c | 0.0 | deportes_previo | Angers SCO vs. Racing Club de Lens: O/U 6.5 |
| $-91.92 | 95.0c | 0.0 | deportes_previo | Sudan vs. Senegal: O/U 5.5 |
| $-88.06 | 96.0c | 0.0 | deportes_previo | Spread: Pendikspor (-2.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $90.16 | 99.9c | 99.1c | otros_cierre |  | Will a 6.0+ magnitude earthquake occur in United States this month? |
| $42.18 | 99.7c | 99.2c | clima_cierre |  | Stetson Hatters vs. Miami Hurricanes |
| $78.48 | 99.0c | 65.5c | otros_cierre |  | Will Charles Leclerc finish fourth in the 2026 F1 Drivers' Championship? |
| $29.55 | 97.9c | 97.9c | clima_cierre |  | Maple Leafs vs. Hurricanes: O/U 2.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 28965 | abiertas: 3271 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7594 | 98.81c | 98.96% | +0.15 pts | -0.07 a +0.38 | 79 |
| clima_cierre | tocadas | 7090 | 98.83c | 98.89% | +0.06 pts | -0.19 a +0.30 | 79 |
| cripto_cierre | todas | 3523 | 98.53c | 98.01% | -0.51 pts | -0.97 a -0.06 | 70 |
| cripto_cierre | tocadas | 3198 | 98.59c | 97.81% | -0.78 pts | -1.28 a -0.28 | 70 |
| deportes_previo | todas | 13380 | 98.07c | 97.34% | -0.74 pts | -1.00 a -0.47 | 378 |
| deportes_previo | tocadas | 13045 | 98.11c | 97.31% | -0.79 pts | -1.07 a -0.52 | 372 |
| otros_cierre | todas | 3966 | 99.00c | 98.71% | -0.28 pts | -0.63 a +0.07 | 51 |
| otros_cierre | tocadas | 3453 | 98.92c | 98.52% | -0.39 pts | -0.79 a +0.01 | 51 |
| post_fin_90_97 | todas | 502 | 94.00c | 93.82% | -0.17 pts | -2.26 a +1.92 | 31 |
| post_fin_90_97 | tocadas | 429 | 94.06c | 92.77% | -1.29 pts | -3.72 a +1.14 | 31 |
| TOTAL | todas | 28965 | 98.38c | 97.97% | -0.40 pts | -0.56 a -0.24 | 609 |
| TOTAL | tocadas | 27215 | 98.39c | 97.86% | -0.53 pts | -0.70 a -0.36 | 603 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Latina Calcio (-3.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Denmark (-2.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-30.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Union San Felipe vs. Union Espanola: O/U 6.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | Will Drew Sample score the first touchdown?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will "Heartland" be the top global Netflix movie this week?
- 99.8c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Kuala Lumpur be 27°C on November 19?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $280 on November 19?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) finish week of November 16 above $270?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Amazon (AMZN) close at $245-$250 on the final day of trading of the week of Nov 16 – 

## Veredicto

Aun no hay veredicto: van 462 operaciones cerradas en 22.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
