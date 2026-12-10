# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 27.3 de 28 | corridas: 671
- Capital inicial: $1,000.00 | valor actual: $1,096.15 | P&L: $+96.15 (+9.62%)
- Efectivo libre: $3.51 | en ordenes abiertas: $442.42 (5) | en posiciones: $652.98 (10)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1349 colocadas, 581 llenadas, 608 tocadas sin llenarse (sorteo 30%), 155 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 147 | 98.76c | 100.00% | 97.5-100.0% | +1.24 pts | $+126.95 | 0.15 |
| deportes_previo | 310 | 97.96c | 97.56% | 95.8-99.1% | -0.40 pts | $-96.13 | 0.22 |
| otros_cierre | 97 | 99.52c | 100.00% | 96.2-100.0% | +0.48 pts | $+30.40 | 0.86 |
| post_fin_90_97 | 9 | 95.09c | 100.00% | 70.1-100.0% | +4.91 pts | $+27.10 | 0.69 |
| TOTAL | 571 | 98.36c | 98.60% | 97.7-99.5% | +0.24 pts | $+98.90 | 0.33 |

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
| $94.40 | 99.7c | 99.8c | otros_cierre |  | Will "The Hunger Games: Sunrise on the Reaping" 3rd Weekend Box Office be betwee |
| $94.48 | 99.8c | 99.9c | otros_cierre |  | Will Landon Ellis be the 2026 Big Ten Receiving Yards Leader? |
| $15.01 | 99.8c | 98.0c | otros_cierre |  | Will Na'eem Abdul-Rahim Gladding be the 2026 Big Ten Receiving Yards Leader? |
| $103.50 | 98.9c | 97.9c | deportes_previo |  | Big Bash League, Women: 3rd Place vs 4th Place |
| $106.29 | 99.8c | 99.9c | otros_cierre |  | Will Sadie Sink be the #1 searched actor on Google this year? |
| $87.92 | 97.9c | 97.0c | otros_cierre |  | Will Inde Navarrette rank in Google’s Top 5 Most Searched Actors of 2026? |
| $27.61 | 98.3c | 96.9c | otros_cierre |  | Will Jaafar Jackson rank in Google’s Top 5 Most Searched Actors of 2026? |
| $14.15 | 98.8c | 99.4c | clima_cierre |  | Will the highest temperature in Warsaw be 5°C on December 10? |
| $11.49 | 98.2c | 98.7c | deportes_previo |  | Spread: HNK Hajduk Split (-3.5) |
| $98.13 | 98.1c | 97.5c | deportes_previo |  | HNK Hajduk Split vs. FC Nordsjælland: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 36838 | abiertas: 2562 | abiertas mas de 7 dias despues de su fecha de fin: 13

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 9796 | 98.82c | 98.88% | +0.05 pts | -0.15 a +0.26 | 110 |
| clima_cierre | tocadas | 9179 | 98.85c | 98.82% | -0.03 pts | -0.25 a +0.19 | 108 |
| cripto_cierre | todas | 4454 | 98.48c | 97.93% | -0.55 pts | -0.97 a -0.13 | 92 |
| cripto_cierre | tocadas | 4054 | 98.55c | 97.73% | -0.82 pts | -1.27 a -0.36 | 92 |
| deportes_previo | todas | 17325 | 98.07c | 97.20% | -0.87 pts | -1.11 a -0.63 | 518 |
| deportes_previo | tocadas | 16882 | 98.11c | 97.19% | -0.92 pts | -1.16 a -0.67 | 507 |
| otros_cierre | todas | 4641 | 98.98c | 98.81% | -0.17 pts | -0.48 a +0.14 | 55 |
| otros_cierre | tocadas | 4080 | 98.91c | 98.65% | -0.26 pts | -0.61 a +0.09 | 55 |
| post_fin_90_97 | todas | 622 | 93.94c | 94.21% | +0.27 pts | -1.55 a +2.09 | 36 |
| post_fin_90_97 | tocadas | 533 | 94.01c | 93.25% | -0.76 pts | -2.88 a +1.35 | 36 |
| TOTAL | todas | 36838 | 98.37c | 97.89% | -0.48 pts | -0.62 a -0.33 | 811 |
| TOTAL | tocadas | 34728 | 98.39c | 97.80% | -0.59 pts | -0.74 a -0.44 | 798 |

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

Aun no hay veredicto: van 571 operaciones cerradas en 27.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
