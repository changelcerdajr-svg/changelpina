# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 23.1 de 28 | corridas: 562
- Capital inicial: $1,000.00 | valor actual: $958.81 | P&L: $-41.19 (-4.12%)
- Efectivo libre: $0.16 | en ordenes abiertas: $205.14 (3) | en posiciones: $767.75 (11)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1139 colocadas, 492 llenadas, 508 tocadas sin llenarse (sorteo 30%), 136 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 7 | 98.38c | 100.00% | 64.6-100.0% | +1.62 pts | $+8.70 | 0.86 |
| cripto_cierre | 118 | 98.80c | 100.00% | 96.8-100.0% | +1.20 pts | $+95.44 | 0.15 |
| deportes_previo | 264 | 97.96c | 97.04% | 95.1-99.0% | -0.92 pts | $-182.71 | 0.23 |
| otros_cierre | 84 | 99.49c | 100.00% | 95.6-100.0% | +0.51 pts | $+28.54 | 0.89 |
| post_fin_90_97 | 8 | 94.88c | 100.00% | 67.6-100.0% | +5.12 pts | $+23.08 | 0.62 |
| TOTAL | 481 | 98.38c | 98.30% | 97.3-99.4% | -0.07 pts | $-26.95 | 0.34 |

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
| $78.48 | 99.0c | 87.5c | otros_cierre |  | Will Charles Leclerc finish fourth in the 2026 F1 Drivers' Championship? |
| $94.40 | 99.7c | 93.2c | otros_cierre |  | Will "The Hunger Games: Sunrise on the Reaping" 3rd Weekend Box Office be betwee |
| $93.90 | 97.9c | 97.7c | deportes_previo |  | Spread: Salisbury FC (-2.5) |
| $93.13 | 98.3c | 98.3c | deportes_previo |  | Spread: AFC Fylde (-2.5) |
| $91.75 | 97.1c | 100.0c | deportes_previo |  | AFC Fylde vs. Luton Town FC: O/U 0.5 |
| $20.59 | 98.7c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,300 on December 6? |
| $87.28 | 97.9c | 97.5c | clima_cierre |  | Stony Brook Seawolves vs. Miami Hurricanes (W) |
| $94.48 | 99.8c | 99.5c | otros_cierre |  | Will Landon Ellis be the 2026 Big Ten Receiving Yards Leader? |
| $15.01 | 99.8c | 98.0c | otros_cierre |  | Will Na'eem Abdul-Rahim Gladding be the 2026 Big Ten Receiving Yards Leader? |
| $8.57 | 99.7c | 99.5c | cripto_cierre |  | Will Ethereum reach $2,300 November 30-December 6? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 30894 | abiertas: 3110 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7990 | 98.81c | 98.92% | +0.11 pts | -0.11 a +0.34 | 86 |
| clima_cierre | tocadas | 7470 | 98.84c | 98.85% | +0.01 pts | -0.23 a +0.25 | 86 |
| cripto_cierre | todas | 3699 | 98.52c | 97.78% | -0.74 pts | -1.21 a -0.26 | 82 |
| cripto_cierre | tocadas | 3355 | 98.59c | 97.56% | -1.03 pts | -1.55 a -0.51 | 82 |
| deportes_previo | todas | 14597 | 98.07c | 97.41% | -0.67 pts | -0.92 a -0.41 | 400 |
| deportes_previo | tocadas | 14222 | 98.11c | 97.39% | -0.71 pts | -0.97 a -0.46 | 392 |
| otros_cierre | todas | 4068 | 99.00c | 98.75% | -0.26 pts | -0.60 a +0.08 | 51 |
| otros_cierre | tocadas | 3554 | 98.93c | 98.56% | -0.36 pts | -0.75 a +0.03 | 51 |
| post_fin_90_97 | todas | 540 | 93.97c | 94.26% | +0.29 pts | -1.65 a +2.24 | 31 |
| post_fin_90_97 | tocadas | 461 | 94.04c | 93.28% | -0.76 pts | -3.03 a +1.51 | 31 |
| TOTAL | todas | 30894 | 98.37c | 97.97% | -0.40 pts | -0.56 a -0.25 | 650 |
| TOTAL | tocadas | 29062 | 98.39c | 97.86% | -0.52 pts | -0.69 a -0.36 | 642 |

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

Aun no hay veredicto: van 481 operaciones cerradas en 23.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
