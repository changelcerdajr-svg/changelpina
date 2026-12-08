# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 24.7 de 28 | corridas: 606
- Capital inicial: $1,000.00 | valor actual: $1,034.67 | P&L: $+34.67 (+3.47%)
- Efectivo libre: $4.66 | en ordenes abiertas: $206.14 (2) | en posiciones: $829.09 (12)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1234 colocadas, 537 llenadas, 553 tocadas sin llenarse (sorteo 30%), 142 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 133 | 98.78c | 100.00% | 97.2-100.0% | +1.22 pts | $+111.66 | 0.15 |
| deportes_previo | 287 | 97.94c | 97.33% | 95.5-99.0% | -0.61 pts | $-135.07 | 0.22 |
| otros_cierre | 89 | 99.50c | 100.00% | 95.9-100.0% | +0.50 pts | $+29.64 | 0.86 |
| post_fin_90_97 | 8 | 94.88c | 100.00% | 67.6-100.0% | +5.12 pts | $+23.08 | 0.62 |
| TOTAL | 525 | 98.36c | 98.47% | 97.5-99.5% | +0.11 pts | $+39.89 | 0.33 |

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
| $94.48 | 99.8c | 99.6c | otros_cierre |  | Will Landon Ellis be the 2026 Big Ten Receiving Yards Leader? |
| $15.01 | 99.8c | 98.0c | otros_cierre |  | Will Na'eem Abdul-Rahim Gladding be the 2026 Big Ten Receiving Yards Leader? |
| $96.49 | 96.0c | 96.0c | post_fin_90_97 |  | Will 8+ ships transit the Strait of Hormuz on any day week of November 30? |
| $13.00 | 99.8c | 99.8c | otros_cierre |  | Next Grok Model (4.8+) released by December 7, 2026? |
| $101.72 | 98.9c | 97.5c | deportes_previo |  | Celtics vs. Hawks: O/U 182.5 |
| $103.50 | 98.9c | 96.8c | deportes_previo |  | Big Bash League, Women: 3rd Place vs 4th Place |
| $103.50 | 98.6c | 98.4c | deportes_previo |  | Spread: Persik Kediri (-3.5) |
| $14.78 | 97.8c | 97.2c | deportes_previo |  | PSM Makassar vs. Persik Kediri: O/U 6.5 |
| $91.05 | 98.0c | 98.0c | deportes_previo |  | Persiba Balikpapan vs. Persis Solo: O/U 6.5 |
| $11.01 | 99.6c | 99.6c | otros_cierre |  | Will AutoZone Q1 domestic same store sales growth be below 0.5%? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 33833 | abiertas: 2072 | abiertas mas de 7 dias despues de su fecha de fin: 35

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8777 | 98.83c | 98.91% | +0.08 pts | -0.14 a +0.30 | 96 |
| clima_cierre | tocadas | 8213 | 98.85c | 98.84% | -0.01 pts | -0.24 a +0.22 | 95 |
| cripto_cierre | todas | 4018 | 98.50c | 97.91% | -0.59 pts | -1.03 a -0.15 | 84 |
| cripto_cierre | tocadas | 3650 | 98.56c | 97.70% | -0.86 pts | -1.35 a -0.38 | 84 |
| deportes_previo | todas | 16208 | 98.07c | 97.30% | -0.77 pts | -1.02 a -0.53 | 461 |
| deportes_previo | tocadas | 15809 | 98.11c | 97.29% | -0.82 pts | -1.07 a -0.57 | 452 |
| otros_cierre | todas | 4228 | 98.97c | 98.75% | -0.22 pts | -0.56 a +0.11 | 53 |
| otros_cierre | tocadas | 3709 | 98.89c | 98.57% | -0.32 pts | -0.70 a +0.06 | 53 |
| post_fin_90_97 | todas | 602 | 93.96c | 94.35% | +0.40 pts | -1.44 a +2.23 | 34 |
| post_fin_90_97 | tocadas | 513 | 94.03c | 93.37% | -0.66 pts | -2.79 a +1.48 | 34 |
| TOTAL | todas | 33833 | 98.36c | 97.92% | -0.44 pts | -0.59 a -0.29 | 728 |
| TOTAL | tocadas | 31894 | 98.38c | 97.82% | -0.56 pts | -0.71 a -0.40 | 718 |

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

Aun no hay veredicto: van 525 operaciones cerradas en 24.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
