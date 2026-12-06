# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 22.8 de 28 | corridas: 554
- Capital inicial: $1,000.00 | valor actual: $937.38 | P&L: $-62.62 (-6.26%)
- Efectivo libre: $0.00 | en ordenes abiertas: $598.14 (8) | en posiciones: $355.36 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1115 colocadas, 479 llenadas, 494 tocadas sin llenarse (sorteo 30%), 134 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 7 | 98.38c | 100.00% | 64.6-100.0% | +1.62 pts | $+8.70 | 0.86 |
| cripto_cierre | 116 | 98.84c | 100.00% | 96.8-100.0% | +1.16 pts | $+89.91 | 0.15 |
| deportes_previo | 260 | 97.96c | 97.00% | 95.1-98.9% | -0.97 pts | $-189.88 | 0.23 |
| otros_cierre | 84 | 99.49c | 100.00% | 95.6-100.0% | +0.51 pts | $+28.54 | 0.89 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 474 | 98.40c | 98.27% | 97.3-99.4% | -0.13 pts | $-46.50 | 0.34 |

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
| $91.03 | 93.0c | 78.5c | post_fin_90_97 |  | Will the highest temperature in Los Angeles be between 64-65°F on December 5? |
| $78.48 | 99.0c | 97.6c | otros_cierre |  | Will Charles Leclerc finish fourth in the 2026 F1 Drivers' Championship? |
| $5.04 | 95.0c | 94.0c | deportes_previo |  | Spread: Melbourne Victory FC (-2.5) |
| $90.65 | 99.1c | 99.1c | deportes_previo |  | Spread: Persebaya Surabaya (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 30537 | abiertas: 3051 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7954 | 98.81c | 98.93% | +0.12 pts | -0.11 a +0.34 | 85 |
| clima_cierre | tocadas | 7436 | 98.84c | 98.86% | +0.02 pts | -0.22 a +0.26 | 85 |
| cripto_cierre | todas | 3686 | 98.52c | 97.78% | -0.75 pts | -1.22 a -0.27 | 82 |
| cripto_cierre | tocadas | 3346 | 98.59c | 97.55% | -1.04 pts | -1.56 a -0.52 | 82 |
| deportes_previo | todas | 14298 | 98.07c | 97.39% | -0.69 pts | -0.94 a -0.43 | 395 |
| deportes_previo | tocadas | 13926 | 98.11c | 97.38% | -0.74 pts | -1.00 a -0.48 | 387 |
| otros_cierre | todas | 4067 | 99.00c | 98.75% | -0.26 pts | -0.60 a +0.08 | 51 |
| otros_cierre | tocadas | 3553 | 98.93c | 98.56% | -0.36 pts | -0.75 a +0.03 | 51 |
| post_fin_90_97 | todas | 532 | 93.99c | 94.17% | +0.18 pts | -1.79 a +2.16 | 31 |
| post_fin_90_97 | tocadas | 453 | 94.07c | 93.16% | -0.91 pts | -3.22 a +1.39 | 31 |
| TOTAL | todas | 30537 | 98.37c | 97.96% | -0.41 pts | -0.57 a -0.26 | 644 |
| TOTAL | tocadas | 28714 | 98.39c | 97.86% | -0.53 pts | -0.70 a -0.37 | 636 |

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

Aun no hay veredicto: van 474 operaciones cerradas en 22.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
