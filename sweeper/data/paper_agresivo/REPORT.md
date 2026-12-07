# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 23.4 de 28 | corridas: 572
- Capital inicial: $1,000.00 | valor actual: $985.52 | P&L: $-14.48 (-1.45%)
- Efectivo libre: $0.00 | en ordenes abiertas: $206.71 (3) | en posiciones: $779.61 (11)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1151 colocadas, 499 llenadas, 513 tocadas sin llenarse (sorteo 30%), 136 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 119 | 98.80c | 100.00% | 96.9-100.0% | +1.20 pts | $+95.71 | 0.15 |
| deportes_previo | 268 | 97.95c | 97.10% | 95.2-99.0% | -0.85 pts | $-172.38 | 0.23 |
| otros_cierre | 85 | 99.48c | 100.00% | 95.7-100.0% | +0.52 pts | $+29.33 | 0.90 |
| post_fin_90_97 | 8 | 94.88c | 100.00% | 67.6-100.0% | +5.12 pts | $+23.08 | 0.62 |
| TOTAL | 488 | 98.36c | 98.33% | 97.3-99.4% | -0.03 pts | $-13.68 | 0.34 |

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
| $94.82 | 98.3c | 98.8c | deportes_previo |  | Spread: FC Famalicão (-3.5) |
| $19.69 | 99.8c | 99.4c | deportes_previo |  | Eastern Kentucky Colonels vs. Auburn Tigers |
| $92.29 | 99.8c | 99.8c | deportes_previo |  | Medgar Evers Cougars vs. New Haven Chargers |
| $94.48 | 99.8c | 99.6c | otros_cierre |  | Will Landon Ellis be the 2026 Big Ten Receiving Yards Leader? |
| $15.01 | 99.8c | 98.0c | otros_cierre |  | Will Na'eem Abdul-Rahim Gladding be the 2026 Big Ten Receiving Yards Leader? |
| $98.55 | 99.9c | 99.9c | otros_cierre |  | Will Palmeiras win the 2026 Copa do Brasil? |
| $98.55 | 97.8c | 97.8c | deportes_previo |  | Spread: CA Rosario Central (-2.5) |
| $73.09 | 95.0c | 95.0c | deportes_previo |  | Spread: CA Boca Juniors (-2.5) |
| $8.57 | 99.7c | 99.5c | cripto_cierre |  | Will Ethereum reach $2,300 November 30-December 6? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 31633 | abiertas: 2760 | abiertas mas de 7 dias despues de su fecha de fin: 4

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8230 | 98.82c | 98.91% | +0.09 pts | -0.13 a +0.31 | 90 |
| clima_cierre | tocadas | 7690 | 98.84c | 98.84% | +0.00 pts | -0.24 a +0.24 | 89 |
| cripto_cierre | todas | 3798 | 98.51c | 97.84% | -0.67 pts | -1.13 a -0.21 | 82 |
| cripto_cierre | tocadas | 3444 | 98.58c | 97.62% | -0.96 pts | -1.46 a -0.45 | 82 |
| deportes_previo | todas | 14974 | 98.06c | 97.33% | -0.74 pts | -0.99 a -0.48 | 422 |
| deportes_previo | tocadas | 14585 | 98.10c | 97.31% | -0.79 pts | -1.05 a -0.54 | 414 |
| otros_cierre | todas | 4076 | 99.00c | 98.75% | -0.25 pts | -0.59 a +0.09 | 51 |
| otros_cierre | tocadas | 3562 | 98.93c | 98.57% | -0.36 pts | -0.75 a +0.03 | 51 |
| post_fin_90_97 | todas | 555 | 93.95c | 94.23% | +0.28 pts | -1.64 a +2.21 | 32 |
| post_fin_90_97 | tocadas | 476 | 94.02c | 93.28% | -0.74 pts | -2.97 a +1.49 | 32 |
| TOTAL | todas | 31633 | 98.36c | 97.93% | -0.43 pts | -0.59 a -0.28 | 677 |
| TOTAL | tocadas | 29757 | 98.38c | 97.83% | -0.55 pts | -0.72 a -0.39 | 668 |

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

Aun no hay veredicto: van 488 operaciones cerradas en 23.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
