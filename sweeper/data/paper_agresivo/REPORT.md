# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 28.4 de 28 | corridas: 699
- Capital inicial: $1,000.00 | valor actual: $1,098.41 | P&L: $+98.41 (+9.84%)
- Efectivo libre: $123.23 | en ordenes abiertas: $448.75 (6) | en posiciones: $529.21 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1359 colocadas, 581 llenadas, 608 tocadas sin llenarse (sorteo 30%), 164 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 9 | 98.32c | 100.00% | 70.1-100.0% | +1.68 pts | $+10.75 | 0.80 |
| cripto_cierre | 147 | 98.76c | 100.00% | 97.5-100.0% | +1.24 pts | $+126.95 | 0.15 |
| deportes_previo | 312 | 97.96c | 97.57% | 95.9-99.1% | -0.39 pts | $-94.02 | 0.22 |
| otros_cierre | 97 | 99.52c | 100.00% | 96.2-100.0% | +0.48 pts | $+30.40 | 0.86 |
| post_fin_90_97 | 9 | 95.09c | 100.00% | 70.1-100.0% | +4.91 pts | $+27.10 | 0.69 |
| TOTAL | 574 | 98.36c | 98.61% | 97.7-99.5% | +0.24 pts | $+101.19 | 0.33 |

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
| $106.29 | 99.8c | 99.6c | otros_cierre |  | Will Sadie Sink be the #1 searched actor on Google this year? |
| $87.92 | 97.9c | 97.1c | otros_cierre |  | Will Inde Navarrette rank in Google’s Top 5 Most Searched Actors of 2026? |
| $27.61 | 98.3c | 96.2c | otros_cierre |  | Will Jaafar Jackson rank in Google’s Top 5 Most Searched Actors of 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 37570 | abiertas: 2688 | abiertas mas de 7 dias despues de su fecha de fin: 12

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 10114 | 98.83c | 98.86% | +0.03 pts | -0.17 a +0.24 | 115 |
| clima_cierre | tocadas | 9486 | 98.86c | 98.81% | -0.05 pts | -0.27 a +0.17 | 113 |
| cripto_cierre | todas | 4522 | 98.49c | 97.97% | -0.52 pts | -0.93 a -0.11 | 92 |
| cripto_cierre | tocadas | 4120 | 98.55c | 97.77% | -0.78 pts | -1.23 a -0.33 | 92 |
| deportes_previo | todas | 17524 | 98.07c | 97.21% | -0.86 pts | -1.10 a -0.62 | 522 |
| deportes_previo | tocadas | 17061 | 98.11c | 97.20% | -0.90 pts | -1.15 a -0.66 | 510 |
| otros_cierre | todas | 4788 | 98.97c | 98.81% | -0.16 pts | -0.47 a +0.14 | 57 |
| otros_cierre | tocadas | 4225 | 98.90c | 98.65% | -0.25 pts | -0.59 a +0.10 | 57 |
| post_fin_90_97 | todas | 622 | 93.94c | 94.21% | +0.27 pts | -1.55 a +2.09 | 36 |
| post_fin_90_97 | tocadas | 533 | 94.01c | 93.25% | -0.76 pts | -2.88 a +1.35 | 36 |
| TOTAL | todas | 37570 | 98.37c | 97.90% | -0.47 pts | -0.61 a -0.33 | 822 |
| TOTAL | tocadas | 35425 | 98.39c | 97.81% | -0.58 pts | -0.73 a -0.43 | 808 |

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

Positivo en papel: edge +0.25 pts por dolar invertido y +9.84% sobre el capital, ya con el supuesto de 30% de llenado. Ojo: es simulacion; el llenado real, la profundidad del libro y los mercados que se quedan sin resolver pueden cambiar el resultado.
