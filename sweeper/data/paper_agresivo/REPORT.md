# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 20.7 de 28 | corridas: 499
- Capital inicial: $1,000.00 | valor actual: $912.11 | P&L: $-87.89 (-8.79%)
- Efectivo libre: $0.60 | en ordenes abiertas: $557.48 (8) | en posiciones: $354.28 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 992 colocadas, 436 llenadas, 434 tocadas sin llenarse (sorteo 30%), 114 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 111 | 98.86c | 100.00% | 96.7-100.0% | +1.14 pts | $+85.67 | 0.15 |
| deportes_previo | 237 | 97.95c | 96.72% | 94.6-98.8% | -1.23 pts | $-221.11 | 0.23 |
| otros_cierre | 72 | 99.50c | 100.00% | 94.9-100.0% | +0.50 pts | $+23.63 | 0.97 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 432 | 98.38c | 98.11% | 97.0-99.4% | -0.28 pts | $-87.64 | 0.35 |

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
| $84.68 | 98.9c | 99.5c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $90.16 | 99.9c | 99.1c | otros_cierre |  | Will a 6.0+ magnitude earthquake occur in United States this month? |
| $90.59 | 99.9c | 99.9c | deportes_previo |  | Overwatch: Dallas Fuel vs Team Solo Mid - Game 2 Winner |
| $88.85 | 99.0c | 99.0c | otros_cierre |  | Will the US add between 50k and 75k jobs in November? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 27301 | abiertas: 2632 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7177 | 98.80c | 98.97% | +0.17 pts | -0.06 a +0.40 | 74 |
| clima_cierre | tocadas | 6699 | 98.82c | 98.90% | +0.07 pts | -0.18 a +0.32 | 74 |
| cripto_cierre | todas | 3365 | 98.54c | 98.37% | -0.18 pts | -0.60 a +0.25 | 55 |
| cripto_cierre | tocadas | 3050 | 98.61c | 98.20% | -0.41 pts | -0.88 a +0.06 | 55 |
| deportes_previo | todas | 12672 | 98.06c | 97.26% | -0.80 pts | -1.08 a -0.52 | 369 |
| deportes_previo | tocadas | 12370 | 98.09c | 97.23% | -0.86 pts | -1.14 a -0.58 | 364 |
| otros_cierre | todas | 3589 | 99.02c | 98.66% | -0.36 pts | -0.73 a +0.02 | 48 |
| otros_cierre | tocadas | 3094 | 98.93c | 98.45% | -0.48 pts | -0.92 a -0.05 | 48 |
| post_fin_90_97 | todas | 498 | 93.99c | 93.78% | -0.22 pts | -2.32 a +1.89 | 31 |
| post_fin_90_97 | tocadas | 425 | 94.06c | 92.71% | -1.35 pts | -3.80 a +1.10 | 31 |
| TOTAL | todas | 27301 | 98.36c | 97.97% | -0.40 pts | -0.56 a -0.23 | 577 |
| TOTAL | tocadas | 25638 | 98.38c | 97.85% | -0.53 pts | -0.70 a -0.35 | 572 |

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

Aun no hay veredicto: van 432 operaciones cerradas en 20.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
