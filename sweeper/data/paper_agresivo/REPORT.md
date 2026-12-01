# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 18.0 de 28 | corridas: 431
- Capital inicial: $1,000.00 | valor actual: $834.54 | P&L: $-165.46 (-16.55%)
- Efectivo libre: $0.00 | en ordenes abiertas: $393.33 (7) | en posiciones: $443.35 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 850 colocadas, 376 llenadas, 373 tocadas sin llenarse (sorteo 30%), 94 expiradas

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
| $53.71 | 95.7c | 99.0c | deportes_previo |  | Will Newcastle United Jets win on 2026-12-01? |
| $83.52 | 99.8c | 95.0c | deportes_previo |  | Spread: Imisli FK (-1.5) |
| $31.41 | 98.6c | 98.6c | deportes_previo |  | Spread: Buriram United (-3.5) |
| $83.85 | 95.0c | 95.0c | deportes_previo |  | Spread: Kyoto Sanga FC (-2.5) |
| $83.53 | 99.2c | 99.2c | otros_cierre |  | Will ISM Manufacturing PMI be below 52.0 in November? |
| $48.81 | 98.4c | 98.4c | otros_cierre |  | Will ISM Manufacturing PMI be between 52.0 and 52.9 in November? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 23429 | abiertas: 2367 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6117 | 98.80c | 98.94% | +0.14 pts | -0.12 a +0.39 | 65 |
| clima_cierre | tocadas | 5707 | 98.83c | 98.86% | +0.03 pts | -0.24 a +0.30 | 65 |
| cripto_cierre | todas | 2872 | 98.57c | 98.43% | -0.14 pts | -0.59 a +0.31 | 45 |
| cripto_cierre | tocadas | 2590 | 98.63c | 98.26% | -0.37 pts | -0.87 a +0.13 | 45 |
| deportes_previo | todas | 10931 | 98.05c | 97.19% | -0.86 pts | -1.16 a -0.55 | 326 |
| deportes_previo | tocadas | 10674 | 98.08c | 97.17% | -0.92 pts | -1.22 a -0.61 | 321 |
| otros_cierre | todas | 3022 | 99.00c | 98.44% | -0.56 pts | -1.00 a -0.12 | 47 |
| otros_cierre | tocadas | 2592 | 98.91c | 98.19% | -0.72 pts | -1.23 a -0.21 | 47 |
| post_fin_90_97 | todas | 487 | 94.00c | 93.63% | -0.36 pts | -2.52 a +1.79 | 31 |
| post_fin_90_97 | tocadas | 415 | 94.07c | 92.53% | -1.54 pts | -4.05 a +0.97 | 31 |
| TOTAL | todas | 23429 | 98.35c | 97.89% | -0.46 pts | -0.64 a -0.28 | 514 |
| TOTAL | tocadas | 21978 | 98.36c | 97.77% | -0.59 pts | -0.79 a -0.40 | 509 |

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

Aun no hay veredicto: van 369 operaciones cerradas en 18.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
