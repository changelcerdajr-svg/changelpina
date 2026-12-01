# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 17.4 de 28 | corridas: 417
- Capital inicial: $1,000.00 | valor actual: $826.76 | P&L: $-173.24 (-17.32%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $416.10 (7) | en posiciones: $413.73 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 819 colocadas, 364 llenadas, 356 tocadas sin llenarse (sorteo 30%), 92 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 93 | 98.87c | 100.00% | 96.0-100.0% | +1.13 pts | $+71.05 | 0.16 |
| deportes_previo | 198 | 97.98c | 96.20% | 93.5-98.6% | -1.78 pts | $-276.10 | 0.24 |
| otros_cierre | 55 | 99.56c | 100.00% | 93.5-100.0% | +0.44 pts | $+16.11 | 0.34 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 357 | 98.41c | 97.77% | 96.4-99.2% | -0.64 pts | $-170.17 | 0.25 |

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
| $35.36 | 99.8c | 96.4c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $4.5m and $5.5m at auction? |
| $87.27 | 99.8c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $53.43 | 99.2c | 98.4c | otros_cierre |  | Will "Hershey" 5-Day Opening Weekend Box Office be between 5m and 6m? |
| $58.52 | 99.7c | 99.7c | otros_cierre |  | Will OpenAI’s valuation be between $900B and $1.00T at the end of November 2026? |
| $11.70 | 96.5c | 96.5c | deportes_previo |  | Southeast Missouri State Redhawks vs. Wichita State Shockers |
| $75.68 | 99.6c | 99.6c | cripto_cierre |  | Dogecoin Up or Down - November 30, 4:00PM-8:00PM ET |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 22176 | abiertas: 3049 | abiertas mas de 7 dias despues de su fecha de fin: 11

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5940 | 98.80c | 98.92% | +0.13 pts | -0.13 a +0.39 | 64 |
| clima_cierre | tocadas | 5540 | 98.83c | 98.84% | +0.02 pts | -0.26 a +0.30 | 64 |
| cripto_cierre | todas | 2749 | 98.57c | 98.36% | -0.21 pts | -0.68 a +0.26 | 45 |
| cripto_cierre | tocadas | 2507 | 98.64c | 98.21% | -0.43 pts | -0.95 a +0.08 | 45 |
| deportes_previo | todas | 10751 | 98.04c | 97.24% | -0.80 pts | -1.11 a -0.50 | 312 |
| deportes_previo | tocadas | 10500 | 98.08c | 97.22% | -0.86 pts | -1.17 a -0.55 | 307 |
| otros_cierre | todas | 2283 | 98.93c | 97.94% | -0.99 pts | -1.57 a -0.41 | 47 |
| otros_cierre | tocadas | 2098 | 98.88c | 97.76% | -1.12 pts | -1.75 a -0.49 | 47 |
| post_fin_90_97 | todas | 453 | 94.03c | 93.16% | -0.88 pts | -3.18 a +1.43 | 31 |
| post_fin_90_97 | tocadas | 384 | 94.10c | 91.93% | -2.17 pts | -4.87 a +0.52 | 31 |
| TOTAL | todas | 22176 | 98.32c | 97.82% | -0.50 pts | -0.69 a -0.31 | 499 |
| TOTAL | tocadas | 21029 | 98.35c | 97.72% | -0.63 pts | -0.83 a -0.43 | 494 |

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

Aun no hay veredicto: van 357 operaciones cerradas en 17.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
