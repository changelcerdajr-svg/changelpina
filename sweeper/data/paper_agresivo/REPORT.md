# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 25.9 de 28 | corridas: 636
- Capital inicial: $1,000.00 | valor actual: $1,065.76 | P&L: $+65.76 (+6.58%)
- Efectivo libre: $0.00 | en ordenes abiertas: $440.51 (5) | en posiciones: $630.22 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1282 colocadas, 557 llenadas, 575 tocadas sin llenarse (sorteo 30%), 145 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 140 | 98.78c | 100.00% | 97.3-100.0% | +1.22 pts | $+118.25 | 0.15 |
| deportes_previo | 297 | 97.93c | 97.43% | 95.7-99.1% | -0.50 pts | $-115.50 | 0.22 |
| otros_cierre | 95 | 99.51c | 100.00% | 96.1-100.0% | +0.49 pts | $+30.30 | 0.87 |
| post_fin_90_97 | 9 | 95.09c | 100.00% | 70.1-100.0% | +4.91 pts | $+27.10 | 0.69 |
| TOTAL | 549 | 98.36c | 98.54% | 97.6-99.5% | +0.18 pts | $+70.73 | 0.33 |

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
| $103.50 | 98.9c | 97.8c | deportes_previo |  | Big Bash League, Women: 3rd Place vs 4th Place |
| $106.55 | 97.8c | 98.0c | deportes_previo |  | Psim Yogyakarta vs. PSS Sleman: O/U 6.5 |
| $22.09 | 97.9c | 96.5c | deportes_previo |  | Spread: Arema FC (-3.5) |
| $87.72 | 98.9c | 95.0c | deportes_previo |  | Spread: Java United FC (-3.5) |
| $106.47 | 97.7c | 97.7c | deportes_previo |  | Spread: Odisha FC (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 35323 | abiertas: 2095 | abiertas mas de 7 dias despues de su fecha de fin: 16

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 9266 | 98.82c | 98.91% | +0.09 pts | -0.12 a +0.30 | 101 |
| clima_cierre | tocadas | 8675 | 98.85c | 98.86% | +0.01 pts | -0.21 a +0.23 | 99 |
| cripto_cierre | todas | 4180 | 98.50c | 97.92% | -0.58 pts | -1.01 a -0.15 | 87 |
| cripto_cierre | tocadas | 3809 | 98.56c | 97.72% | -0.85 pts | -1.32 a -0.38 | 87 |
| deportes_previo | todas | 16795 | 98.07c | 97.25% | -0.82 pts | -1.07 a -0.58 | 493 |
| deportes_previo | tocadas | 16372 | 98.11c | 97.24% | -0.87 pts | -1.12 a -0.63 | 483 |
| otros_cierre | todas | 4473 | 98.98c | 98.79% | -0.19 pts | -0.51 a +0.13 | 54 |
| otros_cierre | tocadas | 3927 | 98.91c | 98.62% | -0.28 pts | -0.65 a +0.08 | 54 |
| post_fin_90_97 | todas | 609 | 93.96c | 94.25% | +0.29 pts | -1.54 a +2.13 | 35 |
| post_fin_90_97 | tocadas | 520 | 94.04c | 93.27% | -0.77 pts | -2.90 a +1.37 | 35 |
| TOTAL | todas | 35323 | 98.36c | 97.91% | -0.46 pts | -0.60 a -0.31 | 770 |
| TOTAL | tocadas | 33303 | 98.38c | 97.82% | -0.57 pts | -0.72 a -0.41 | 758 |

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

Aun no hay veredicto: van 549 operaciones cerradas en 25.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
