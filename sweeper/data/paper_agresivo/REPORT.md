# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 15.7 de 28 | corridas: 372
- Capital inicial: $1,000.00 | valor actual: $879.69 | P&L: $-120.31 (-12.03%)
- Efectivo libre: $2.32 | en ordenes abiertas: $255.68 (3) | en posiciones: $618.65 (9)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 734 colocadas, 335 llenadas, 314 tocadas sin llenarse (sorteo 30%), 82 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 89 | 98.86c | 100.00% | 95.9-100.0% | +1.14 pts | $+68.88 | 0.16 |
| deportes_previo | 176 | 98.02c | 96.42% | 93.5-98.8% | -1.60 pts | $-222.43 | 0.24 |
| otros_cierre | 52 | 99.56c | 100.00% | 93.1-100.0% | +0.44 pts | $+15.78 | 0.31 |
| post_fin_90_97 | 4 | 95.70c | 100.00% | 51.0-100.0% | +4.30 pts | $+6.48 | 0.65 |
| TOTAL | 326 | 98.45c | 97.95% | 96.5-99.3% | -0.50 pts | $-123.35 | 0.25 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-99.67 | 97.3c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |
| $-98.93 | 97.3c | 0.0 | deportes_previo | Spread: Kuwait (-2.5) |
| $-95.89 | 97.4c | 0.0 | deportes_previo | FC Schalke 04 vs. VfB Stuttgart: Neither team to score first? |
| $-95.66 | 97.6c | 0.0 | deportes_previo | Angers SCO vs. Racing Club de Lens: O/U 6.5 |
| $-91.92 | 95.0c | 0.0 | deportes_previo | Sudan vs. Senegal: O/U 5.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $91.77 | 99.8c | 99.7c | otros_cierre | si | Pakistan military action against Afghanistan by November 15, 2026? |
| $35.36 | 99.8c | 98.1c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $4.5m and $5.5m at auction? |
| $87.27 | 99.8c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $93.96 | 96.5c | 99.8c | post_fin_90_97 |  | Will the highest temperature in Dallas be between 74-75°F on November 28? |
| $86.14 | 99.8c | 99.0c | otros_cierre |  | Will Jess Wilson be the next Premier of Victoria? |
| $44.02 | 99.7c | 99.5c | otros_cierre |  | Will the next Claude Opus model (5.6+) be released on November 28, 2026? |
| $5.53 | 99.7c | 99.7c | otros_cierre |  | Will the next Grok model (4.8+) be released on November 28, 2026? |
| $87.01 | 95.0c | 99.5c | deportes_previo |  | Suwon FC vs. Chungbuk Cheongju FC: O/U 0.5 |
| $87.60 | 96.9c | 95.3c | deportes_previo |  | Spread: Tōkyō Verdy (-1.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 19672 | abiertas: 3345 | abiertas mas de 7 dias despues de su fecha de fin: 8

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5299 | 98.80c | 99.00% | +0.20 pts | -0.07 a +0.47 | 53 |
| clima_cierre | tocadas | 4942 | 98.83c | 98.93% | +0.10 pts | -0.18 a +0.39 | 53 |
| cripto_cierre | todas | 2446 | 98.57c | 98.24% | -0.32 pts | -0.84 a +0.19 | 43 |
| cripto_cierre | tocadas | 2225 | 98.63c | 98.07% | -0.56 pts | -1.13 a +0.00 | 43 |
| deportes_previo | todas | 9493 | 98.04c | 97.28% | -0.76 pts | -1.09 a -0.44 | 263 |
| deportes_previo | tocadas | 9263 | 98.08c | 97.26% | -0.81 pts | -1.14 a -0.49 | 258 |
| otros_cierre | todas | 2086 | 98.93c | 97.84% | -1.08 pts | -1.70 a -0.46 | 45 |
| otros_cierre | tocadas | 1926 | 98.88c | 97.66% | -1.22 pts | -1.89 a -0.55 | 45 |
| post_fin_90_97 | todas | 348 | 94.07c | 91.38% | -2.69 pts | -5.61 a +0.23 | 30 |
| post_fin_90_97 | tocadas | 297 | 94.14c | 89.90% | -4.24 pts | -7.64 a -0.85 | 30 |
| TOTAL | todas | 19672 | 98.33c | 97.82% | -0.52 pts | -0.72 a -0.31 | 434 |
| TOTAL | tocadas | 18653 | 98.36c | 97.72% | -0.64 pts | -0.85 a -0.43 | 429 |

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

Aun no hay veredicto: van 326 operaciones cerradas en 15.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
