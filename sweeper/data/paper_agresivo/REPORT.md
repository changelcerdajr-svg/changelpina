# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 17.8 de 28 | corridas: 427
- Capital inicial: $1,000.00 | valor actual: $835.30 | P&L: $-164.70 (-16.47%)
- Efectivo libre: $0.00 | en ordenes abiertas: $724.44 (11) | en posiciones: $112.23 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 841 colocadas, 371 llenadas, 366 tocadas sin llenarse (sorteo 30%), 93 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 96 | 98.90c | 100.00% | 96.2-100.0% | +1.10 pts | $+71.89 | 0.16 |
| deportes_previo | 202 | 97.97c | 96.25% | 93.7-98.6% | -1.72 pts | $-271.01 | 0.23 |
| otros_cierre | 60 | 99.57c | 100.00% | 94.0-100.0% | +0.43 pts | $+17.03 | 1.03 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 369 | 98.42c | 97.83% | 96.5-99.3% | -0.60 pts | $-163.32 | 0.36 |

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
| $58.52 | 99.7c | 99.7c | otros_cierre |  | Will OpenAI’s valuation be between $900B and $1.00T at the end of November 2026? |
| $53.71 | 95.7c | 93.2c | deportes_previo |  | Will Newcastle United Jets win on 2026-12-01? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 23323 | abiertas: 2325 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6084 | 98.80c | 98.95% | +0.15 pts | -0.10 a +0.41 | 64 |
| clima_cierre | tocadas | 5675 | 98.83c | 98.87% | +0.04 pts | -0.23 a +0.32 | 64 |
| cripto_cierre | todas | 2868 | 98.57c | 98.43% | -0.14 pts | -0.59 a +0.31 | 45 |
| cripto_cierre | tocadas | 2587 | 98.63c | 98.26% | -0.37 pts | -0.87 a +0.13 | 45 |
| deportes_previo | todas | 10878 | 98.04c | 97.21% | -0.83 pts | -1.14 a -0.53 | 319 |
| deportes_previo | tocadas | 10621 | 98.08c | 97.19% | -0.89 pts | -1.20 a -0.58 | 314 |
| otros_cierre | todas | 3006 | 99.00c | 98.44% | -0.57 pts | -1.01 a -0.12 | 47 |
| otros_cierre | tocadas | 2576 | 98.91c | 98.18% | -0.74 pts | -1.25 a -0.22 | 47 |
| post_fin_90_97 | todas | 487 | 94.00c | 93.63% | -0.36 pts | -2.52 a +1.79 | 31 |
| post_fin_90_97 | tocadas | 415 | 94.07c | 92.53% | -1.54 pts | -4.05 a +0.97 | 31 |
| TOTAL | todas | 23323 | 98.34c | 97.90% | -0.45 pts | -0.63 a -0.27 | 506 |
| TOTAL | tocadas | 21874 | 98.36c | 97.78% | -0.58 pts | -0.77 a -0.39 | 501 |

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

Aun no hay veredicto: van 369 operaciones cerradas en 17.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
