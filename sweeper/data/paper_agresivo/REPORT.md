# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 24.3 de 28 | corridas: 595
- Capital inicial: $1,000.00 | valor actual: $1,017.84 | P&L: $+17.84 (+1.78%)
- Efectivo libre: $4.34 | en ordenes abiertas: $109.55 (2) | en posiciones: $900.43 (11)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1209 colocadas, 522 llenadas, 544 tocadas sin llenarse (sorteo 30%), 141 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 126 | 98.80c | 100.00% | 97.0-100.0% | +1.20 pts | $+102.32 | 0.16 |
| deportes_previo | 281 | 97.96c | 97.25% | 95.4-99.0% | -0.70 pts | $-151.28 | 0.22 |
| otros_cierre | 88 | 99.50c | 100.00% | 95.8-100.0% | +0.50 pts | $+29.63 | 0.87 |
| post_fin_90_97 | 8 | 94.88c | 100.00% | 67.6-100.0% | +5.12 pts | $+23.08 | 0.62 |
| TOTAL | 511 | 98.37c | 98.41% | 97.5-99.5% | +0.04 pts | $+14.33 | 0.33 |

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
| $96.49 | 96.0c | 95.5c | post_fin_90_97 |  | Will 8+ ships transit the Strait of Hormuz on any day week of November 30? |
| $100.90 | 95.0c | 95.0c | deportes_previo |  | Spread: Guiseley AFC (-1.5) |
| $100.90 | 97.8c | 98.8c | deportes_previo |  | Spread: Aguilas FC (-1.5) |
| $5.31 | 99.8c | 100.0c | otros_cierre |  | Will Apple (AAPL) close above $340 on December 7? |
| $100.90 | 96.0c | 100.0c | cripto_cierre |  | Google (GOOGL) Up or Down on December 7? |
| $100.94 | 96.0c | 96.0c | cripto_cierre |  | Apple (AAPL) Up or Down on December 7? |
| $100.94 | 99.9c | 99.9c | cripto_cierre |  | Meta (META) Up or Down on December 7? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 33232 | abiertas: 2262 | abiertas mas de 7 dias despues de su fecha de fin: 4

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8570 | 98.82c | 98.89% | +0.07 pts | -0.15 a +0.29 | 95 |
| clima_cierre | tocadas | 8018 | 98.85c | 98.83% | -0.02 pts | -0.25 a +0.21 | 94 |
| cripto_cierre | todas | 3992 | 98.50c | 97.90% | -0.60 pts | -1.05 a -0.16 | 84 |
| cripto_cierre | tocadas | 3625 | 98.57c | 97.68% | -0.88 pts | -1.37 a -0.40 | 84 |
| deportes_previo | todas | 15961 | 98.07c | 97.32% | -0.75 pts | -0.99 a -0.50 | 449 |
| deportes_previo | tocadas | 15566 | 98.11c | 97.31% | -0.80 pts | -1.05 a -0.55 | 441 |
| otros_cierre | todas | 4107 | 99.00c | 98.76% | -0.25 pts | -0.58 a +0.09 | 51 |
| otros_cierre | tocadas | 3589 | 98.93c | 98.58% | -0.35 pts | -0.73 a +0.04 | 51 |
| post_fin_90_97 | todas | 602 | 93.96c | 94.35% | +0.40 pts | -1.44 a +2.23 | 34 |
| post_fin_90_97 | tocadas | 513 | 94.03c | 93.37% | -0.66 pts | -2.79 a +1.48 | 34 |
| TOTAL | todas | 33232 | 98.36c | 97.92% | -0.44 pts | -0.59 a -0.29 | 713 |
| TOTAL | tocadas | 31311 | 98.38c | 97.82% | -0.56 pts | -0.72 a -0.40 | 704 |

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

Aun no hay veredicto: van 511 operaciones cerradas en 24.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
