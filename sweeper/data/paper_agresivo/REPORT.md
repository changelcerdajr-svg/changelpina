# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 32.3 de 28 | corridas: 779
- Capital inicial: $1,000.00 | valor actual: $1,092.84 | P&L: $+92.84 (+9.28%)
- Efectivo libre: $681.68 | en ordenes abiertas: $0.00 (0) | en posiciones: $419.73 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $197.90 en 2 posiciones
- Ordenes virtuales: 1359 colocadas, 581 llenadas, 608 tocadas sin llenarse (sorteo 30%), 170 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 9 | 98.32c | 100.00% | 70.1-100.0% | +1.68 pts | $+10.75 | 0.80 |
| cripto_cierre | 147 | 98.76c | 100.00% | 97.5-100.0% | +1.24 pts | $+126.95 | 0.15 |
| deportes_previo | 312 | 97.96c | 97.57% | 95.9-99.1% | -0.39 pts | $-94.02 | 0.22 |
| otros_cierre | 99 | 99.52c | 100.00% | 96.3-100.0% | +0.48 pts | $+30.62 | 0.97 |
| post_fin_90_97 | 9 | 95.09c | 100.00% | 70.1-100.0% | +4.91 pts | $+27.10 | 0.69 |
| TOTAL | 576 | 98.37c | 98.61% | 97.7-99.5% | +0.24 pts | $+101.41 | 0.35 |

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
| $94.40 | 99.7c | 99.8c | otros_cierre | si | Will "The Hunger Games: Sunrise on the Reaping" 3rd Weekend Box Office be betwee |
| $103.50 | 98.9c | 97.4c | deportes_previo | si | Big Bash League, Women: 3rd Place vs 4th Place |
| $106.29 | 99.8c | 99.7c | otros_cierre |  | Will Sadie Sink be the #1 searched actor on Google this year? |
| $87.92 | 97.9c | 97.1c | otros_cierre |  | Will Inde Navarrette rank in Google’s Top 5 Most Searched Actors of 2026? |
| $27.61 | 98.3c | 76.0c | otros_cierre |  | Will Jaafar Jackson rank in Google’s Top 5 Most Searched Actors of 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 40228 | abiertas: 30 | abiertas mas de 7 dias despues de su fecha de fin: 19

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 10847 | 98.83c | 98.88% | +0.04 pts | -0.15 a +0.24 | 122 |
| clima_cierre | tocadas | 10179 | 98.86c | 98.82% | -0.04 pts | -0.25 a +0.17 | 120 |
| cripto_cierre | todas | 4878 | 98.49c | 98.09% | -0.40 pts | -0.78 a -0.02 | 93 |
| cripto_cierre | tocadas | 4450 | 98.56c | 97.91% | -0.65 pts | -1.06 a -0.23 | 93 |
| deportes_previo | todas | 18749 | 98.07c | 97.16% | -0.90 pts | -1.14 a -0.67 | 565 |
| deportes_previo | tocadas | 18251 | 98.11c | 97.16% | -0.95 pts | -1.19 a -0.72 | 552 |
| otros_cierre | todas | 5123 | 98.96c | 98.75% | -0.21 pts | -0.51 a +0.10 | 64 |
| otros_cierre | tocadas | 4552 | 98.89c | 98.59% | -0.29 pts | -0.63 a +0.05 | 64 |
| post_fin_90_97 | todas | 631 | 93.94c | 94.14% | +0.20 pts | -1.62 a +2.02 | 37 |
| post_fin_90_97 | tocadas | 542 | 94.01c | 93.17% | -0.83 pts | -2.94 a +1.27 | 37 |
| TOTAL | todas | 40228 | 98.37c | 97.89% | -0.48 pts | -0.62 a -0.34 | 881 |
| TOTAL | tocadas | 37974 | 98.40c | 97.81% | -0.59 pts | -0.74 a -0.45 | 866 |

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

Positivo en papel: edge +0.25 pts por dolar invertido y +9.28% sobre el capital, ya con el supuesto de 30% de llenado. Ojo: es simulacion; el llenado real, la profundidad del libro y los mercados que se quedan sin resolver pueden cambiar el resultado.
