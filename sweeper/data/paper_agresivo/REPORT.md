# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 22.7 de 28 | corridas: 553
- Capital inicial: $1,000.00 | valor actual: $929.86 | P&L: $-70.14 (-7.01%)
- Efectivo libre: $0.00 | en ordenes abiertas: $432.51 (7) | en posiciones: $519.18 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1110 colocadas, 479 llenadas, 492 tocadas sin llenarse (sorteo 30%), 132 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 7 | 98.38c | 100.00% | 64.6-100.0% | +1.62 pts | $+8.70 | 0.86 |
| cripto_cierre | 116 | 98.84c | 100.00% | 96.8-100.0% | +1.16 pts | $+89.91 | 0.15 |
| deportes_previo | 258 | 97.96c | 96.97% | 95.0-98.9% | -0.98 pts | $-191.69 | 0.23 |
| otros_cierre | 84 | 99.49c | 100.00% | 95.6-100.0% | +0.51 pts | $+28.54 | 0.89 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 472 | 98.40c | 98.26% | 97.3-99.4% | -0.14 pts | $-48.31 | 0.34 |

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
| $91.03 | 93.0c | 78.5c | post_fin_90_97 |  | Will the highest temperature in Los Angeles be between 64-65°F on December 5? |
| $78.48 | 99.0c | 91.5c | otros_cierre |  | Will Charles Leclerc finish fourth in the 2026 F1 Drivers' Championship? |
| $73.10 | 97.7c | 97.0c | deportes_previo |  | Spread: Iwaki FC (-3.5) |
| $90.72 | 99.9c | 99.5c | deportes_previo |  | Map 2 Total Rounds: Over/Under 21.5 |
| $5.04 | 95.0c | 95.0c | deportes_previo |  | Spread: Melbourne Victory FC (-2.5) |
| $90.65 | 99.1c | 99.1c | deportes_previo |  | Spread: Persebaya Surabaya (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 30456 | abiertas: 3074 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7915 | 98.81c | 98.94% | +0.13 pts | -0.10 a +0.35 | 84 |
| clima_cierre | tocadas | 7399 | 98.84c | 98.86% | +0.03 pts | -0.21 a +0.27 | 84 |
| cripto_cierre | todas | 3682 | 98.52c | 97.77% | -0.75 pts | -1.22 a -0.28 | 82 |
| cripto_cierre | tocadas | 3342 | 98.59c | 97.55% | -1.04 pts | -1.56 a -0.52 | 82 |
| deportes_previo | todas | 14263 | 98.07c | 97.39% | -0.69 pts | -0.94 a -0.43 | 394 |
| deportes_previo | tocadas | 13892 | 98.11c | 97.38% | -0.74 pts | -1.00 a -0.47 | 386 |
| otros_cierre | todas | 4064 | 99.00c | 98.75% | -0.26 pts | -0.60 a +0.08 | 51 |
| otros_cierre | tocadas | 3550 | 98.93c | 98.56% | -0.36 pts | -0.75 a +0.03 | 51 |
| post_fin_90_97 | todas | 532 | 93.99c | 94.17% | +0.18 pts | -1.79 a +2.16 | 31 |
| post_fin_90_97 | tocadas | 453 | 94.07c | 93.16% | -0.91 pts | -3.22 a +1.39 | 31 |
| TOTAL | todas | 30456 | 98.37c | 97.96% | -0.41 pts | -0.57 a -0.25 | 642 |
| TOTAL | tocadas | 28636 | 98.39c | 97.86% | -0.53 pts | -0.70 a -0.37 | 634 |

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

Aun no hay veredicto: van 472 operaciones cerradas en 22.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
