# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 20.8 de 28 | corridas: 501
- Capital inicial: $1,000.00 | valor actual: $908.67 | P&L: $-91.33 (-9.13%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $552.19 (8) | en posiciones: $361.20 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 998 colocadas, 438 llenadas, 437 tocadas sin llenarse (sorteo 30%), 115 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 111 | 98.86c | 100.00% | 96.7-100.0% | +1.14 pts | $+85.67 | 0.15 |
| deportes_previo | 238 | 97.96c | 96.73% | 94.6-98.8% | -1.22 pts | $-221.02 | 0.23 |
| otros_cierre | 73 | 99.49c | 100.00% | 95.0-100.0% | +0.51 pts | $+24.57 | 0.99 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 434 | 98.39c | 98.12% | 97.0-99.4% | -0.27 pts | $-86.61 | 0.35 |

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
| $90.98 | 97.8c | 97.8c | deportes_previo |  | Spread: Kawasaki Frontale (-2.5) |
| $88.85 | 99.0c | 94.8c | otros_cierre |  | Will the US add between 50k and 75k jobs in November? |
| $91.21 | 99.1c | 98.9c | otros_cierre |  | Will the US national average gas price be less than $3.4800 on December 4? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 27361 | abiertas: 2643 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7207 | 98.80c | 98.96% | +0.16 pts | -0.07 a +0.40 | 75 |
| clima_cierre | tocadas | 6728 | 98.82c | 98.89% | +0.06 pts | -0.19 a +0.31 | 75 |
| cripto_cierre | todas | 3368 | 98.54c | 98.37% | -0.17 pts | -0.60 a +0.25 | 55 |
| cripto_cierre | tocadas | 3052 | 98.60c | 98.20% | -0.41 pts | -0.87 a +0.06 | 55 |
| deportes_previo | todas | 12687 | 98.06c | 97.26% | -0.79 pts | -1.07 a -0.52 | 369 |
| deportes_previo | tocadas | 12385 | 98.09c | 97.23% | -0.86 pts | -1.14 a -0.57 | 364 |
| otros_cierre | todas | 3601 | 99.01c | 98.67% | -0.35 pts | -0.72 a +0.02 | 48 |
| otros_cierre | tocadas | 3102 | 98.93c | 98.45% | -0.48 pts | -0.91 a -0.05 | 48 |
| post_fin_90_97 | todas | 498 | 93.99c | 93.78% | -0.22 pts | -2.32 a +1.89 | 31 |
| post_fin_90_97 | tocadas | 425 | 94.06c | 92.71% | -1.35 pts | -3.80 a +1.10 | 31 |
| TOTAL | todas | 27361 | 98.36c | 97.97% | -0.40 pts | -0.56 a -0.23 | 578 |
| TOTAL | tocadas | 25692 | 98.38c | 97.85% | -0.52 pts | -0.70 a -0.35 | 573 |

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

Aun no hay veredicto: van 434 operaciones cerradas en 20.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
