# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 21.5 de 28 | corridas: 519
- Capital inicial: $1,000.00 | valor actual: $933.09 | P&L: $-66.91 (-6.69%)
- Efectivo libre: $0.00 | en ordenes abiertas: $710.17 (10) | en posiciones: $223.93 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1047 colocadas, 456 llenadas, 461 tocadas sin llenarse (sorteo 30%), 120 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 115 | 98.84c | 100.00% | 96.8-100.0% | +1.16 pts | $+89.68 | 0.15 |
| deportes_previo | 246 | 97.95c | 96.84% | 94.8-98.9% | -1.11 pts | $-207.62 | 0.23 |
| otros_cierre | 80 | 99.48c | 100.00% | 95.4-100.0% | +0.52 pts | $+27.87 | 0.92 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 453 | 98.40c | 98.20% | 97.1-99.4% | -0.20 pts | $-65.90 | 0.35 |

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
| $92.81 | 99.9c | 99.7c | deportes_previo |  | Counter-Strike: RED Canids Academy vs underw0rld - Map 2 Winner |
| $40.96 | 99.5c | 99.4c | otros_cierre |  | Manchester City punishment announced by December 4? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 28461 | abiertas: 2864 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7469 | 98.80c | 98.96% | +0.15 pts | -0.08 a +0.38 | 78 |
| clima_cierre | tocadas | 6970 | 98.83c | 98.88% | +0.05 pts | -0.19 a +0.30 | 78 |
| cripto_cierre | todas | 3490 | 98.53c | 98.25% | -0.28 pts | -0.71 a +0.15 | 61 |
| cripto_cierre | tocadas | 3167 | 98.59c | 98.07% | -0.52 pts | -0.99 a -0.05 | 61 |
| deportes_previo | todas | 13068 | 98.07c | 97.28% | -0.79 pts | -1.06 a -0.52 | 377 |
| deportes_previo | tocadas | 12746 | 98.10c | 97.26% | -0.85 pts | -1.12 a -0.57 | 371 |
| otros_cierre | todas | 3932 | 99.00c | 98.73% | -0.28 pts | -0.62 a +0.07 | 50 |
| otros_cierre | tocadas | 3422 | 98.92c | 98.54% | -0.38 pts | -0.78 a +0.02 | 50 |
| post_fin_90_97 | todas | 502 | 94.00c | 93.82% | -0.17 pts | -2.26 a +1.92 | 31 |
| post_fin_90_97 | tocadas | 429 | 94.06c | 92.77% | -1.29 pts | -3.72 a +1.14 | 31 |
| TOTAL | todas | 28461 | 98.38c | 97.98% | -0.40 pts | -0.56 a -0.24 | 597 |
| TOTAL | tocadas | 26734 | 98.39c | 97.87% | -0.52 pts | -0.69 a -0.35 | 591 |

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

Aun no hay veredicto: van 453 operaciones cerradas en 21.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
