# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 25.5 de 28 | corridas: 625
- Capital inicial: $1,000.00 | valor actual: $1,064.48 | P&L: $+64.48 (+6.45%)
- Efectivo libre: $0.04 | en ordenes abiertas: $323.30 (4) | en posiciones: $743.94 (10)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1265 colocadas, 550 llenadas, 568 tocadas sin llenarse (sorteo 30%), 143 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 137 | 98.78c | 100.00% | 97.3-100.0% | +1.22 pts | $+116.79 | 0.15 |
| deportes_previo | 293 | 97.91c | 97.39% | 95.6-99.1% | -0.52 pts | $-117.09 | 0.22 |
| otros_cierre | 93 | 99.51c | 100.00% | 96.0-100.0% | +0.49 pts | $+29.90 | 0.88 |
| post_fin_90_97 | 9 | 95.09c | 100.00% | 70.1-100.0% | +4.91 pts | $+27.10 | 0.69 |
| TOTAL | 540 | 98.34c | 98.51% | 97.6-99.5% | +0.17 pts | $+67.27 | 0.33 |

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
| $94.48 | 99.8c | 99.6c | otros_cierre |  | Will Landon Ellis be the 2026 Big Ten Receiving Yards Leader? |
| $15.01 | 99.8c | 98.0c | otros_cierre |  | Will Na'eem Abdul-Rahim Gladding be the 2026 Big Ten Receiving Yards Leader? |
| $101.72 | 98.9c | 99.0c | deportes_previo |  | Celtics vs. Hawks: O/U 182.5 |
| $103.50 | 98.9c | 96.8c | deportes_previo |  | Big Bash League, Women: 3rd Place vs 4th Place |
| $106.28 | 99.8c | 99.8c | deportes_previo |  | Wagner Seahawks vs. St. John's Red Storm |
| $7.27 | 98.1c | 99.5c | deportes_previo |  | Bryant Bulldogs vs. Kentucky Wildcats |
| $106.32 | 99.9c | 99.9c | deportes_previo |  | Games Total: O/U 2.5 |
| $106.28 | 99.8c | 99.8c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 8, 2026? |
| $8.68 | 97.9c | 94.0c | otros_cierre |  | Google Year in Search 2026 released by December 8? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 34772 | abiertas: 2242 | abiertas mas de 7 dias despues de su fecha de fin: 10

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 9114 | 98.83c | 98.91% | +0.09 pts | -0.12 a +0.30 | 99 |
| clima_cierre | tocadas | 8527 | 98.85c | 98.86% | +0.01 pts | -0.21 a +0.23 | 97 |
| cripto_cierre | todas | 4143 | 98.50c | 97.90% | -0.60 pts | -1.03 a -0.16 | 87 |
| cripto_cierre | tocadas | 3775 | 98.56c | 97.70% | -0.87 pts | -1.34 a -0.39 | 87 |
| deportes_previo | todas | 16500 | 98.07c | 97.24% | -0.83 pts | -1.08 a -0.59 | 482 |
| deportes_previo | tocadas | 16088 | 98.11c | 97.23% | -0.88 pts | -1.13 a -0.63 | 472 |
| otros_cierre | todas | 4409 | 98.98c | 98.80% | -0.18 pts | -0.50 a +0.14 | 53 |
| otros_cierre | tocadas | 3865 | 98.90c | 98.63% | -0.27 pts | -0.64 a +0.09 | 53 |
| post_fin_90_97 | todas | 606 | 93.96c | 94.22% | +0.26 pts | -1.58 a +2.11 | 35 |
| post_fin_90_97 | tocadas | 517 | 94.03c | 93.23% | -0.80 pts | -2.95 a +1.34 | 35 |
| TOTAL | todas | 34772 | 98.37c | 97.90% | -0.46 pts | -0.61 a -0.31 | 756 |
| TOTAL | tocadas | 32772 | 98.38c | 97.81% | -0.57 pts | -0.73 a -0.42 | 744 |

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

Aun no hay veredicto: van 540 operaciones cerradas en 25.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
