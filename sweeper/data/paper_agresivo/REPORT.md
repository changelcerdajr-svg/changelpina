# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 23.5 de 28 | corridas: 573
- Capital inicial: $1,000.00 | valor actual: $985.64 | P&L: $-14.36 (-1.44%)
- Efectivo libre: $0.00 | en ordenes abiertas: $401.82 (6) | en posiciones: $586.24 (9)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1154 colocadas, 499 llenadas, 513 tocadas sin llenarse (sorteo 30%), 136 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 119 | 98.80c | 100.00% | 96.9-100.0% | +1.20 pts | $+95.71 | 0.15 |
| deportes_previo | 269 | 97.95c | 97.11% | 95.2-99.0% | -0.83 pts | $-170.74 | 0.23 |
| otros_cierre | 86 | 99.49c | 100.00% | 95.7-100.0% | +0.51 pts | $+29.43 | 0.89 |
| post_fin_90_97 | 8 | 94.88c | 100.00% | 67.6-100.0% | +5.12 pts | $+23.08 | 0.62 |
| TOTAL | 490 | 98.37c | 98.34% | 97.4-99.4% | -0.03 pts | $-11.94 | 0.34 |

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
| $94.40 | 99.7c | 99.8c | otros_cierre |  | Will "The Hunger Games: Sunrise on the Reaping" 3rd Weekend Box Office be betwee |
| $19.69 | 99.8c | 99.4c | deportes_previo |  | Eastern Kentucky Colonels vs. Auburn Tigers |
| $92.29 | 99.8c | 99.8c | deportes_previo |  | Medgar Evers Cougars vs. New Haven Chargers |
| $94.48 | 99.8c | 99.6c | otros_cierre |  | Will Landon Ellis be the 2026 Big Ten Receiving Yards Leader? |
| $15.01 | 99.8c | 98.0c | otros_cierre |  | Will Na'eem Abdul-Rahim Gladding be the 2026 Big Ten Receiving Yards Leader? |
| $98.55 | 97.8c | 98.2c | deportes_previo |  | Spread: CA Rosario Central (-2.5) |
| $73.09 | 95.0c | 93.0c | deportes_previo |  | Spread: CA Boca Juniors (-2.5) |
| $8.57 | 99.7c | 99.5c | cripto_cierre |  | Will Ethereum reach $2,300 November 30-December 6? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 31762 | abiertas: 2664 | abiertas mas de 7 dias despues de su fecha de fin: 4

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8251 | 98.82c | 98.91% | +0.09 pts | -0.13 a +0.31 | 90 |
| clima_cierre | tocadas | 7710 | 98.84c | 98.85% | +0.00 pts | -0.23 a +0.24 | 89 |
| cripto_cierre | todas | 3805 | 98.51c | 97.84% | -0.66 pts | -1.12 a -0.20 | 82 |
| cripto_cierre | tocadas | 3447 | 98.58c | 97.62% | -0.96 pts | -1.46 a -0.45 | 82 |
| deportes_previo | todas | 15061 | 98.07c | 97.32% | -0.75 pts | -1.00 a -0.49 | 425 |
| deportes_previo | tocadas | 14672 | 98.10c | 97.30% | -0.80 pts | -1.06 a -0.54 | 417 |
| otros_cierre | todas | 4076 | 99.00c | 98.75% | -0.25 pts | -0.59 a +0.09 | 51 |
| otros_cierre | tocadas | 3562 | 98.93c | 98.57% | -0.36 pts | -0.75 a +0.03 | 51 |
| post_fin_90_97 | todas | 569 | 93.95c | 94.38% | +0.43 pts | -1.45 a +2.31 | 32 |
| post_fin_90_97 | tocadas | 489 | 94.01c | 93.46% | -0.56 pts | -2.73 a +1.62 | 32 |
| TOTAL | todas | 31762 | 98.36c | 97.93% | -0.43 pts | -0.59 a -0.28 | 680 |
| TOTAL | tocadas | 29880 | 98.38c | 97.83% | -0.55 pts | -0.72 a -0.39 | 671 |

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

Aun no hay veredicto: van 490 operaciones cerradas en 23.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
