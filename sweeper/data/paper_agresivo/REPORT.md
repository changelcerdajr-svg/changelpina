# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 17.2 de 28 | corridas: 410
- Capital inicial: $1,000.00 | valor actual: $816.18 | P&L: $-183.82 (-18.38%)
- Efectivo libre: $0.00 | en ordenes abiertas: $364.10 (7) | en posiciones: $454.37 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 800 colocadas, 357 llenadas, 346 tocadas sin llenarse (sorteo 30%), 90 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 91 | 98.87c | 100.00% | 95.9-100.0% | +1.13 pts | $+69.22 | 0.16 |
| deportes_previo | 192 | 98.00c | 96.12% | 93.4-98.6% | -1.88 pts | $-285.62 | 0.24 |
| otros_cierre | 55 | 99.56c | 100.00% | 93.5-100.0% | +0.44 pts | $+16.11 | 0.34 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 349 | 98.42c | 97.72% | 96.3-99.2% | -0.70 pts | $-181.53 | 0.25 |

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
| $53.43 | 99.2c | 98.4c | otros_cierre |  | Will "Hershey" 5-Day Opening Weekend Box Office be between 5m and 6m? |
| $22.58 | 96.0c | 96.0c | deportes_previo |  | Spread: Punjab FC (-2.5) |
| $23.83 | 98.4c | 99.0c | deportes_previo |  | Spread: FSK Bukovyna Chernivtsi (-1.5) |
| $58.52 | 99.7c | 99.7c | otros_cierre |  | Will OpenAI’s valuation be between $900B and $1.00T at the end of November 2026? |
| $81.60 | 97.1c | 97.2c | deportes_previo |  | Spread: US Lecce (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 21696 | abiertas: 3163 | abiertas mas de 7 dias despues de su fecha de fin: 11

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5835 | 98.80c | 98.92% | +0.12 pts | -0.14 a +0.39 | 63 |
| clima_cierre | tocadas | 5442 | 98.83c | 98.84% | +0.01 pts | -0.27 a +0.30 | 63 |
| cripto_cierre | todas | 2664 | 98.56c | 98.31% | -0.25 pts | -0.74 a +0.23 | 45 |
| cripto_cierre | tocadas | 2425 | 98.63c | 98.14% | -0.49 pts | -1.02 a +0.05 | 45 |
| deportes_previo | todas | 10573 | 98.04c | 97.20% | -0.84 pts | -1.14 a -0.53 | 311 |
| deportes_previo | tocadas | 10330 | 98.07c | 97.18% | -0.89 pts | -1.20 a -0.58 | 306 |
| otros_cierre | todas | 2196 | 98.92c | 97.91% | -1.01 pts | -1.61 a -0.42 | 46 |
| otros_cierre | tocadas | 2022 | 98.87c | 97.73% | -1.15 pts | -1.79 a -0.50 | 46 |
| post_fin_90_97 | todas | 428 | 94.09c | 92.76% | -1.34 pts | -3.77 a +1.10 | 31 |
| post_fin_90_97 | tocadas | 360 | 94.17c | 91.39% | -2.78 pts | -5.65 a +0.08 | 31 |
| TOTAL | todas | 21696 | 98.32c | 97.78% | -0.53 pts | -0.73 a -0.34 | 496 |
| TOTAL | tocadas | 20579 | 98.35c | 97.69% | -0.66 pts | -0.86 a -0.46 | 491 |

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

Aun no hay veredicto: van 349 operaciones cerradas en 17.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
