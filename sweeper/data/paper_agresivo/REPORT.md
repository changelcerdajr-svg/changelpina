# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 22.1 de 28 | corridas: 536
- Capital inicial: $1,000.00 | valor actual: $910.72 | P&L: $-89.28 (-8.93%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $581.34 (7) | en posiciones: $358.24 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1080 colocadas, 468 llenadas, 478 tocadas sin llenarse (sorteo 30%), 127 expiradas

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
| $26.66 | 97.8c | 97.8c | deportes_previo |  | Spread: Levante UD (-2.5) |
| $91.21 | 99.7c | 99.7c | deportes_previo |  | CD Nacional vs. Sport Lisboa e Benfica: Neither team to score first? |
| $42.18 | 99.7c | 99.5c | clima_cierre |  | Stetson Hatters vs. Miami Hurricanes |
| $78.48 | 99.0c | 63.9c | otros_cierre |  | Will Charles Leclerc finish fourth in the 2026 F1 Drivers' Championship? |
| $29.55 | 97.9c | 97.3c | clima_cierre |  | Maple Leafs vs. Hurricanes: O/U 2.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 29168 | abiertas: 3143 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7617 | 98.81c | 98.95% | +0.14 pts | -0.08 a +0.37 | 80 |
| clima_cierre | tocadas | 7112 | 98.83c | 98.88% | +0.05 pts | -0.20 a +0.29 | 80 |
| cripto_cierre | todas | 3551 | 98.52c | 98.03% | -0.49 pts | -0.95 a -0.04 | 70 |
| cripto_cierre | tocadas | 3220 | 98.59c | 97.83% | -0.76 pts | -1.26 a -0.26 | 70 |
| deportes_previo | todas | 13464 | 98.07c | 97.34% | -0.73 pts | -1.00 a -0.46 | 379 |
| deportes_previo | tocadas | 13124 | 98.11c | 97.33% | -0.78 pts | -1.05 a -0.51 | 372 |
| otros_cierre | todas | 4033 | 99.00c | 98.74% | -0.27 pts | -0.61 a +0.08 | 51 |
| otros_cierre | tocadas | 3520 | 98.93c | 98.55% | -0.37 pts | -0.77 a +0.02 | 51 |
| post_fin_90_97 | todas | 503 | 94.00c | 93.84% | -0.16 pts | -2.24 a +1.93 | 31 |
| post_fin_90_97 | tocadas | 430 | 94.06c | 92.79% | -1.27 pts | -3.69 a +1.15 | 31 |
| TOTAL | todas | 29168 | 98.38c | 97.98% | -0.40 pts | -0.56 a -0.24 | 611 |
| TOTAL | tocadas | 27406 | 98.39c | 97.87% | -0.52 pts | -0.69 a -0.35 | 604 |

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
