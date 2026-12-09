# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 26.4 de 28 | corridas: 648
- Capital inicial: $1,000.00 | valor actual: $1,089.47 | P&L: $+89.47 (+8.95%)
- Efectivo libre: $0.00 | en ordenes abiertas: $374.67 (7) | en posiciones: $715.96 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1313 colocadas, 570 llenadas, 587 tocadas sin llenarse (sorteo 30%), 149 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 143 | 98.75c | 100.00% | 97.4-100.0% | +1.25 pts | $+125.29 | 0.15 |
| deportes_previo | 305 | 97.95c | 97.52% | 95.8-99.1% | -0.43 pts | $-102.74 | 0.22 |
| otros_cierre | 97 | 99.52c | 100.00% | 96.2-100.0% | +0.48 pts | $+30.40 | 0.86 |
| post_fin_90_97 | 9 | 95.09c | 100.00% | 70.1-100.0% | +4.91 pts | $+27.10 | 0.69 |
| TOTAL | 562 | 98.35c | 98.58% | 97.7-99.5% | +0.22 pts | $+90.63 | 0.33 |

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
| $94.48 | 99.8c | 99.8c | otros_cierre |  | Will Landon Ellis be the 2026 Big Ten Receiving Yards Leader? |
| $15.01 | 99.8c | 98.0c | otros_cierre |  | Will Na'eem Abdul-Rahim Gladding be the 2026 Big Ten Receiving Yards Leader? |
| $103.50 | 98.9c | 98.0c | deportes_previo |  | Big Bash League, Women: 3rd Place vs 4th Place |
| $108.07 | 97.8c | 97.8c | deportes_previo |  | Spread: Tamworth FC (-2.5) |
| $106.29 | 99.8c | 99.8c | otros_cierre |  | Will Sadie Sink be the #1 searched actor on Google this year? |
| $87.92 | 97.9c | 97.9c | otros_cierre |  | Will Inde Navarrette rank in Google’s Top 5 Most Searched Actors of 2026? |
| $106.29 | 99.2c | 99.2c | cripto_cierre |  | Will Bitcoin reach $55,000 on December 9? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 35835 | abiertas: 2305 | abiertas mas de 7 dias despues de su fecha de fin: 13

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 9445 | 98.82c | 98.89% | +0.06 pts | -0.15 a +0.27 | 105 |
| clima_cierre | tocadas | 8844 | 98.85c | 98.84% | -0.02 pts | -0.24 a +0.21 | 103 |
| cripto_cierre | todas | 4292 | 98.49c | 97.90% | -0.59 pts | -1.02 a -0.16 | 90 |
| cripto_cierre | tocadas | 3912 | 98.56c | 97.70% | -0.86 pts | -1.33 a -0.39 | 90 |
| deportes_previo | todas | 16951 | 98.07c | 97.22% | -0.85 pts | -1.09 a -0.61 | 501 |
| deportes_previo | tocadas | 16524 | 98.11c | 97.22% | -0.89 pts | -1.13 a -0.64 | 490 |
| otros_cierre | todas | 4526 | 98.98c | 98.81% | -0.17 pts | -0.49 a +0.14 | 54 |
| otros_cierre | tocadas | 3977 | 98.90c | 98.64% | -0.26 pts | -0.62 a +0.10 | 54 |
| post_fin_90_97 | todas | 621 | 93.94c | 94.20% | +0.26 pts | -1.57 a +2.08 | 36 |
| post_fin_90_97 | tocadas | 532 | 94.01c | 93.23% | -0.78 pts | -2.90 a +1.33 | 36 |
| TOTAL | todas | 35835 | 98.36c | 97.89% | -0.47 pts | -0.62 a -0.33 | 786 |
| TOTAL | tocadas | 33789 | 98.38c | 97.80% | -0.58 pts | -0.74 a -0.43 | 773 |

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

Aun no hay veredicto: van 562 operaciones cerradas en 26.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
