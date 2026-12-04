# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 21.2 de 28 | corridas: 512
- Capital inicial: $1,000.00 | valor actual: $924.48 | P&L: $-75.52 (-7.55%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $633.93 (9) | en posiciones: $291.09 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1023 colocadas, 448 llenadas, 448 tocadas sin llenarse (sorteo 30%), 118 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 113 | 98.86c | 100.00% | 96.7-100.0% | +1.14 pts | $+86.57 | 0.15 |
| deportes_previo | 243 | 97.96c | 96.81% | 94.7-98.9% | -1.15 pts | $-212.19 | 0.23 |
| otros_cierre | 76 | 99.48c | 100.00% | 95.2-100.0% | +0.52 pts | $+26.47 | 0.97 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 444 | 98.39c | 98.17% | 97.1-99.4% | -0.23 pts | $-74.98 | 0.35 |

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
| $16.03 | 96.5c | 97.9c | deportes_previo |  | Will FK Kryvbas Kryvyi Rih win on 2026-12-04? |
| $92.45 | 99.0c | 99.0c | deportes_previo |  | Spread: Wimborne Town FC (-1.5) |
| $92.45 | 96.8c | 96.8c | deportes_previo |  | Wimborne Town FC vs. Bradford City AFC: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 27751 | abiertas: 3210 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7343 | 98.80c | 98.97% | +0.17 pts | -0.06 a +0.40 | 76 |
| clima_cierre | tocadas | 6853 | 98.83c | 98.89% | +0.07 pts | -0.18 a +0.31 | 76 |
| cripto_cierre | todas | 3477 | 98.53c | 98.25% | -0.29 pts | -0.72 a +0.15 | 61 |
| cripto_cierre | tocadas | 3157 | 98.59c | 98.07% | -0.53 pts | -1.00 a -0.05 | 61 |
| deportes_previo | todas | 12805 | 98.06c | 97.28% | -0.78 pts | -1.06 a -0.51 | 370 |
| deportes_previo | tocadas | 12494 | 98.09c | 97.25% | -0.84 pts | -1.13 a -0.56 | 365 |
| otros_cierre | todas | 3625 | 99.01c | 98.68% | -0.34 pts | -0.71 a +0.03 | 48 |
| otros_cierre | tocadas | 3126 | 98.93c | 98.46% | -0.47 pts | -0.90 a -0.04 | 48 |
| post_fin_90_97 | todas | 501 | 94.00c | 93.81% | -0.19 pts | -2.28 a +1.91 | 31 |
| post_fin_90_97 | tocadas | 428 | 94.06c | 92.76% | -1.31 pts | -3.74 a +1.13 | 31 |
| TOTAL | todas | 27751 | 98.37c | 97.97% | -0.40 pts | -0.56 a -0.24 | 586 |
| TOTAL | tocadas | 26058 | 98.38c | 97.85% | -0.53 pts | -0.70 a -0.36 | 581 |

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

Aun no hay veredicto: van 444 operaciones cerradas en 21.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
