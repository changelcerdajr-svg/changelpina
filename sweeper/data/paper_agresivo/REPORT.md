# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 16.0 de 28 | corridas: 380
- Capital inicial: $1,000.00 | valor actual: $781.94 | P&L: $-218.06 (-21.81%)
- Efectivo libre: $0.00 | en ordenes abiertas: $213.18 (5) | en posiciones: $674.42 (11)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 755 colocadas, 342 llenadas, 325 tocadas sin llenarse (sorteo 30%), 83 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 89 | 98.86c | 100.00% | 95.9-100.0% | +1.14 pts | $+68.88 | 0.16 |
| deportes_previo | 178 | 97.99c | 96.47% | 93.6-98.8% | -1.53 pts | $-215.05 | 0.24 |
| otros_cierre | 54 | 99.56c | 100.00% | 93.4-100.0% | +0.44 pts | $+15.93 | 0.31 |
| post_fin_90_97 | 5 | 96.02c | 100.00% | 56.6-100.0% | +3.98 pts | $+9.89 | 0.63 |
| TOTAL | 331 | 98.43c | 97.97% | 96.5-99.4% | -0.45 pts | $-112.41 | 0.25 |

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
| $86.14 | 99.8c | 99.0c | otros_cierre |  | Will Jess Wilson be the next Premier of Victoria? |
| $88.06 | 96.0c | 0.1c | deportes_previo |  | Spread: Pendikspor (-2.5) |
| $81.19 | 98.7c | 81.3c | deportes_previo |  | Pendikspor vs. Igdir FK: O/U 6.5 |
| $6.88 | 95.0c | 93.8c | deportes_previo |  | Pendikspor vs. Igdir FK: O/U 5.5 |
| $53.43 | 99.2c | 99.2c | otros_cierre |  | Will "Hershey" 5-Day Opening Weekend Box Office be between 5m and 6m? |
| $78.25 | 97.9c | 97.5c | deportes_previo |  | Spread: Sunderland AFC (-2.5) |
| $58.62 | 99.7c | 99.3c | deportes_previo |  | Spread: Sunderland AFC (-3.5) |
| $7.44 | 98.7c | 99.6c | cripto_cierre |  | Will the price of Bitcoin be between $54,000 and $56,000 on November 29? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 19918 | abiertas: 3400 | abiertas mas de 7 dias despues de su fecha de fin: 8

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5364 | 98.80c | 98.99% | +0.19 pts | -0.07 a +0.46 | 54 |
| clima_cierre | tocadas | 5003 | 98.83c | 98.92% | +0.09 pts | -0.19 a +0.38 | 54 |
| cripto_cierre | todas | 2465 | 98.56c | 98.26% | -0.31 pts | -0.82 a +0.20 | 43 |
| cripto_cierre | tocadas | 2238 | 98.63c | 98.08% | -0.55 pts | -1.11 a +0.01 | 43 |
| deportes_previo | todas | 9642 | 98.04c | 97.29% | -0.75 pts | -1.07 a -0.43 | 266 |
| deportes_previo | tocadas | 9412 | 98.08c | 97.27% | -0.80 pts | -1.13 a -0.48 | 261 |
| otros_cierre | todas | 2099 | 98.93c | 97.86% | -1.07 pts | -1.69 a -0.46 | 45 |
| otros_cierre | tocadas | 1936 | 98.88c | 97.68% | -1.21 pts | -1.87 a -0.54 | 45 |
| post_fin_90_97 | todas | 348 | 94.07c | 91.38% | -2.69 pts | -5.61 a +0.23 | 30 |
| post_fin_90_97 | tocadas | 297 | 94.14c | 89.90% | -4.24 pts | -7.64 a -0.85 | 30 |
| TOTAL | todas | 19918 | 98.33c | 97.82% | -0.51 pts | -0.71 a -0.31 | 438 |
| TOTAL | tocadas | 18886 | 98.36c | 97.73% | -0.63 pts | -0.84 a -0.42 | 433 |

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

Aun no hay veredicto: van 331 operaciones cerradas en 16.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
