# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 20.3 de 28 | corridas: 489
- Capital inicial: $1,000.00 | valor actual: $864.85 | P&L: $-135.15 (-13.51%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $132.90 (3) | en posiciones: $761.23 (11)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 970 colocadas, 428 llenadas, 427 tocadas sin llenarse (sorteo 30%), 112 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 106 | 98.85c | 100.00% | 96.5-100.0% | +1.15 pts | $+82.31 | 0.15 |
| deportes_previo | 230 | 97.94c | 96.61% | 94.4-98.8% | -1.33 pts | $-231.85 | 0.23 |
| otros_cierre | 69 | 99.57c | 100.00% | 94.7-100.0% | +0.43 pts | $+19.49 | 0.97 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 417 | 98.39c | 98.04% | 96.9-99.3% | -0.35 pts | $-105.87 | 0.35 |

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
| $84.68 | 98.9c | 99.6c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $84.68 | 96.4c | 99.1c | otros_cierre |  | Will Jensen Huang say "Apology" during his GTC Washington, D.C. keynote? |
| $89.20 | 99.7c | 99.9c | deportes_previo |  | Counter-Strike: LAG Gaming vs Detonate - Map 1 Winner |
| $89.67 | 99.7c | 75.5c | deportes_previo |  | Al Hilal Saudi Club vs. Al Diraiyah Saudi Club: Neither team to score first? |
| $50.68 | 98.9c | 98.6c | deportes_previo |  | Spread: Al Diraiyah Saudi Club (-1.5) |
| $87.02 | 96.0c | 96.2c | deportes_previo |  | Spread: RKAV Volendam (-1.5) |
| $89.67 | 98.6c | 88.9c | cripto_cierre |  | Apple (AAPL) Up or Down on December 3? |
| $77.60 | 98.8c | 96.4c | otros_cierre |  | Will Apple (AAPL) close above $350 on December 3? |
| $15.30 | 99.8c | 99.8c | otros_cierre |  | Will Apple (AAPL) close above $355 on December 3? |
| $87.33 | 98.8c | 98.8c | cripto_cierre |  | Meta (META) Up or Down on December 3? |
| $5.41 | 98.9c | 100.0c | cripto_cierre |  | Rocket Lab (RKLB) Up or Down on December 3? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 26798 | abiertas: 2536 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7011 | 98.80c | 98.94% | +0.15 pts | -0.09 a +0.39 | 74 |
| clima_cierre | tocadas | 6541 | 98.82c | 98.87% | +0.05 pts | -0.21 a +0.30 | 74 |
| cripto_cierre | todas | 3306 | 98.54c | 98.49% | -0.05 pts | -0.47 a +0.36 | 50 |
| cripto_cierre | tocadas | 2998 | 98.60c | 98.33% | -0.27 pts | -0.73 a +0.18 | 50 |
| deportes_previo | todas | 12430 | 98.06c | 97.26% | -0.79 pts | -1.07 a -0.51 | 361 |
| deportes_previo | tocadas | 12133 | 98.09c | 97.24% | -0.85 pts | -1.14 a -0.57 | 356 |
| otros_cierre | todas | 3553 | 99.03c | 98.65% | -0.38 pts | -0.76 a -0.00 | 48 |
| otros_cierre | tocadas | 3058 | 98.94c | 98.43% | -0.51 pts | -0.95 a -0.07 | 48 |
| post_fin_90_97 | todas | 498 | 93.99c | 93.78% | -0.22 pts | -2.32 a +1.89 | 31 |
| post_fin_90_97 | tocadas | 425 | 94.06c | 92.71% | -1.35 pts | -3.80 a +1.10 | 31 |
| TOTAL | todas | 26798 | 98.36c | 97.97% | -0.39 pts | -0.56 a -0.22 | 564 |
| TOTAL | tocadas | 25155 | 98.38c | 97.86% | -0.52 pts | -0.69 a -0.34 | 559 |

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

Aun no hay veredicto: van 417 operaciones cerradas en 20.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
