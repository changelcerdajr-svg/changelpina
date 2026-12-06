# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 23.3 de 28 | corridas: 569
- Capital inicial: $1,000.00 | valor actual: $953.44 | P&L: $-46.56 (-4.66%)
- Efectivo libre: $2.52 | en ordenes abiertas: $206.71 (3) | en posiciones: $770.45 (11)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1148 colocadas, 496 llenadas, 513 tocadas sin llenarse (sorteo 30%), 136 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 7 | 98.38c | 100.00% | 64.6-100.0% | +1.62 pts | $+8.70 | 0.86 |
| cripto_cierre | 119 | 98.80c | 100.00% | 96.9-100.0% | +1.20 pts | $+95.71 | 0.15 |
| deportes_previo | 267 | 97.96c | 97.08% | 95.2-99.0% | -0.87 pts | $-176.35 | 0.23 |
| otros_cierre | 84 | 99.49c | 100.00% | 95.6-100.0% | +0.51 pts | $+28.54 | 0.89 |
| post_fin_90_97 | 8 | 94.88c | 100.00% | 67.6-100.0% | +5.12 pts | $+23.08 | 0.62 |
| TOTAL | 485 | 98.37c | 98.32% | 97.3-99.4% | -0.05 pts | $-20.31 | 0.34 |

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
| $78.48 | 99.0c | 66.4c | otros_cierre |  | Will Charles Leclerc finish fourth in the 2026 F1 Drivers' Championship? |
| $94.40 | 99.7c | 99.8c | otros_cierre |  | Will "The Hunger Games: Sunrise on the Reaping" 3rd Weekend Box Office be betwee |
| $95.27 | 96.0c | 96.0c | deportes_previo |  | Spread: Plymouth Parkway FC (-1.5) |
| $87.28 | 97.9c | 98.5c | clima_cierre |  | Stony Brook Seawolves vs. Miami Hurricanes (W) |
| $94.82 | 98.3c | 98.8c | deportes_previo |  | Spread: FC Famalicão (-3.5) |
| $19.69 | 99.8c | 99.1c | deportes_previo |  | Eastern Kentucky Colonels vs. Auburn Tigers |
| $92.29 | 99.8c | 99.8c | deportes_previo |  | Medgar Evers Cougars vs. New Haven Chargers |
| $94.48 | 99.8c | 99.5c | otros_cierre |  | Will Landon Ellis be the 2026 Big Ten Receiving Yards Leader? |
| $15.01 | 99.8c | 98.0c | otros_cierre |  | Will Na'eem Abdul-Rahim Gladding be the 2026 Big Ten Receiving Yards Leader? |
| $8.57 | 99.7c | 99.5c | cripto_cierre |  | Will Ethereum reach $2,300 November 30-December 6? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 31356 | abiertas: 2939 | abiertas mas de 7 dias despues de su fecha de fin: 4

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8140 | 98.82c | 98.91% | +0.09 pts | -0.13 a +0.32 | 89 |
| clima_cierre | tocadas | 7606 | 98.84c | 98.84% | +0.00 pts | -0.24 a +0.24 | 88 |
| cripto_cierre | todas | 3792 | 98.51c | 97.84% | -0.68 pts | -1.14 a -0.21 | 82 |
| cripto_cierre | tocadas | 3440 | 98.58c | 97.62% | -0.96 pts | -1.47 a -0.46 | 82 |
| deportes_previo | todas | 14797 | 98.07c | 97.38% | -0.69 pts | -0.94 a -0.44 | 409 |
| deportes_previo | tocadas | 14411 | 98.11c | 97.37% | -0.74 pts | -1.00 a -0.48 | 401 |
| otros_cierre | todas | 4073 | 99.00c | 98.75% | -0.26 pts | -0.60 a +0.08 | 51 |
| otros_cierre | tocadas | 3559 | 98.93c | 98.57% | -0.36 pts | -0.75 a +0.03 | 51 |
| post_fin_90_97 | todas | 554 | 93.96c | 94.22% | +0.27 pts | -1.66 a +2.20 | 32 |
| post_fin_90_97 | tocadas | 475 | 94.02c | 93.26% | -0.76 pts | -3.00 a +1.48 | 32 |
| TOTAL | todas | 31356 | 98.37c | 97.95% | -0.41 pts | -0.57 a -0.26 | 663 |
| TOTAL | tocadas | 29491 | 98.38c | 97.86% | -0.53 pts | -0.69 a -0.37 | 654 |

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

Aun no hay veredicto: van 485 operaciones cerradas en 23.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
