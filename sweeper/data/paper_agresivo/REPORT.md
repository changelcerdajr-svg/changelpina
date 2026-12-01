# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 17.7 de 28 | corridas: 423
- Capital inicial: $1,000.00 | valor actual: $833.51 | P&L: $-166.49 (-16.65%)
- Efectivo libre: $2.98 | en ordenes abiertas: $406.53 (6) | en posiciones: $426.47 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 833 colocadas, 371 llenadas, 363 tocadas sin llenarse (sorteo 30%), 93 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 95 | 98.89c | 100.00% | 96.1-100.0% | +1.11 pts | $+71.69 | 0.16 |
| deportes_previo | 202 | 97.97c | 96.25% | 93.7-98.6% | -1.72 pts | $-271.01 | 0.23 |
| otros_cierre | 56 | 99.56c | 100.00% | 93.6-100.0% | +0.44 pts | $+16.54 | 0.36 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 364 | 98.41c | 97.80% | 96.5-99.2% | -0.61 pts | $-164.02 | 0.25 |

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
| $91.77 | 99.8c | 99.7c | otros_cierre | si | Pakistan military action against Afghanistan by November 15, 2026? |
| $35.36 | 99.8c | 97.4c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $4.5m and $5.5m at auction? |
| $87.27 | 99.8c | 98.0c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $58.52 | 99.7c | 99.7c | otros_cierre |  | Will OpenAI’s valuation be between $900B and $1.00T at the end of November 2026? |
| $32.86 | 99.8c | 99.8c | otros_cierre |  | Next Google Gemini Flash-Lite Model (3.6+) released by November 30, 2026? |
| $66.97 | 99.7c | 99.7c | cripto_cierre |  | Will Ethereum dip to $1,500 in November? |
| $53.71 | 95.7c | 95.7c | deportes_previo |  | Will Newcastle United Jets win on 2026-12-01? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 23060 | abiertas: 2461 | abiertas mas de 7 dias despues de su fecha de fin: 11

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6013 | 98.80c | 98.94% | +0.14 pts | -0.12 a +0.40 | 64 |
| clima_cierre | tocadas | 5607 | 98.83c | 98.86% | +0.03 pts | -0.24 a +0.31 | 64 |
| cripto_cierre | todas | 2855 | 98.57c | 98.42% | -0.15 pts | -0.60 a +0.30 | 45 |
| cripto_cierre | tocadas | 2574 | 98.63c | 98.25% | -0.38 pts | -0.88 a +0.12 | 45 |
| deportes_previo | todas | 10845 | 98.04c | 97.22% | -0.83 pts | -1.13 a -0.53 | 317 |
| deportes_previo | tocadas | 10589 | 98.08c | 97.20% | -0.89 pts | -1.20 a -0.58 | 312 |
| otros_cierre | todas | 2860 | 99.01c | 98.36% | -0.65 pts | -1.11 a -0.19 | 47 |
| otros_cierre | tocadas | 2455 | 98.91c | 98.09% | -0.83 pts | -1.37 a -0.29 | 47 |
| post_fin_90_97 | todas | 487 | 94.00c | 93.63% | -0.36 pts | -2.52 a +1.79 | 31 |
| post_fin_90_97 | tocadas | 415 | 94.07c | 92.53% | -1.54 pts | -4.05 a +0.97 | 31 |
| TOTAL | todas | 23060 | 98.34c | 97.88% | -0.46 pts | -0.64 a -0.28 | 504 |
| TOTAL | tocadas | 21640 | 98.36c | 97.76% | -0.59 pts | -0.79 a -0.40 | 499 |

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

Aun no hay veredicto: van 364 operaciones cerradas en 17.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
