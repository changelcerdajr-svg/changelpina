# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 16.2 de 28 | corridas: 383
- Capital inicial: $1,000.00 | valor actual: $800.16 | P&L: $-199.84 (-19.98%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $361.62 (7) | en posiciones: $441.19 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 763 colocadas, 343 llenadas, 329 tocadas sin llenarse (sorteo 30%), 84 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 89 | 98.86c | 100.00% | 95.9-100.0% | +1.14 pts | $+68.88 | 0.16 |
| deportes_previo | 183 | 97.99c | 95.91% | 93.0-98.5% | -2.08 pts | $-299.83 | 0.24 |
| otros_cierre | 54 | 99.56c | 100.00% | 93.4-100.0% | +0.44 pts | $+15.93 | 0.31 |
| post_fin_90_97 | 5 | 96.02c | 100.00% | 56.6-100.0% | +3.98 pts | $+9.89 | 0.63 |
| TOTAL | 336 | 98.42c | 97.64% | 96.2-99.2% | -0.79 pts | $-197.19 | 0.25 |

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
| $35.36 | 99.8c | 98.1c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $4.5m and $5.5m at auction? |
| $87.27 | 99.8c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $86.14 | 99.8c | 99.0c | otros_cierre |  | Will Jess Wilson be the next Premier of Victoria? |
| $53.43 | 99.2c | 99.2c | otros_cierre |  | Will "Hershey" 5-Day Opening Weekend Box Office be between 5m and 6m? |
| $7.44 | 98.7c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $54,000 and $56,000 on November 29? |
| $79.77 | 99.7c | 99.7c | cripto_cierre |  | Will the price of Bitcoin be between $56,000 and $58,000 on November 29? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 20135 | abiertas: 3331 | abiertas mas de 7 dias despues de su fecha de fin: 8

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5459 | 98.80c | 98.99% | +0.19 pts | -0.07 a +0.46 | 55 |
| clima_cierre | tocadas | 5091 | 98.83c | 98.92% | +0.09 pts | -0.19 a +0.37 | 55 |
| cripto_cierre | todas | 2469 | 98.56c | 98.26% | -0.30 pts | -0.82 a +0.21 | 43 |
| cripto_cierre | tocadas | 2242 | 98.63c | 98.08% | -0.55 pts | -1.11 a +0.02 | 43 |
| deportes_previo | todas | 9760 | 98.04c | 97.29% | -0.75 pts | -1.07 a -0.43 | 269 |
| deportes_previo | tocadas | 9525 | 98.08c | 97.28% | -0.80 pts | -1.12 a -0.48 | 264 |
| otros_cierre | todas | 2099 | 98.93c | 97.86% | -1.07 pts | -1.69 a -0.46 | 45 |
| otros_cierre | tocadas | 1936 | 98.88c | 97.68% | -1.21 pts | -1.87 a -0.54 | 45 |
| post_fin_90_97 | todas | 348 | 94.07c | 91.38% | -2.69 pts | -5.61 a +0.23 | 30 |
| post_fin_90_97 | tocadas | 297 | 94.14c | 89.90% | -4.24 pts | -7.64 a -0.85 | 30 |
| TOTAL | todas | 20135 | 98.33c | 97.83% | -0.50 pts | -0.70 a -0.30 | 442 |
| TOTAL | tocadas | 19091 | 98.36c | 97.73% | -0.63 pts | -0.84 a -0.42 | 437 |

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

Aun no hay veredicto: van 336 operaciones cerradas en 16.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
