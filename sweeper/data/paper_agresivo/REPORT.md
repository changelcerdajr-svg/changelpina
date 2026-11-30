# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 17.4 de 28 | corridas: 416
- Capital inicial: $1,000.00 | valor actual: $756.76 | P&L: $-243.24 (-24.32%)
- Efectivo libre: $2.34 | en ordenes abiertas: $334.89 (6) | en posiciones: $487.11 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 816 colocadas, 362 llenadas, 356 tocadas sin llenarse (sorteo 30%), 92 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 93 | 98.87c | 100.00% | 96.0-100.0% | +1.13 pts | $+71.05 | 0.16 |
| deportes_previo | 196 | 97.99c | 96.16% | 93.5-98.6% | -1.83 pts | $-281.59 | 0.24 |
| otros_cierre | 55 | 99.56c | 100.00% | 93.5-100.0% | +0.44 pts | $+16.11 | 0.34 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 355 | 98.42c | 97.75% | 96.4-99.2% | -0.66 pts | $-175.66 | 0.25 |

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
| $35.36 | 99.8c | 99.9c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $4.5m and $5.5m at auction? |
| $87.27 | 99.8c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $53.43 | 99.2c | 98.4c | otros_cierre |  | Will "Hershey" 5-Day Opening Weekend Box Office be between 5m and 6m? |
| $58.52 | 99.7c | 99.7c | otros_cierre |  | Will OpenAI’s valuation be between $900B and $1.00T at the end of November 2026? |
| $81.62 | 98.4c | 99.5c | deportes_previo |  | Spread: US Grosseto (-2.5) |
| $79.14 | 95.0c | 15.0c | deportes_previo |  | Spread: Latina Calcio (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 22077 | abiertas: 3126 | abiertas mas de 7 dias despues de su fecha de fin: 11

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5900 | 98.80c | 98.92% | +0.12 pts | -0.14 a +0.38 | 64 |
| clima_cierre | tocadas | 5501 | 98.83c | 98.84% | +0.01 pts | -0.27 a +0.29 | 64 |
| cripto_cierre | todas | 2748 | 98.57c | 98.36% | -0.21 pts | -0.68 a +0.26 | 45 |
| cripto_cierre | tocadas | 2506 | 98.64c | 98.20% | -0.44 pts | -0.95 a +0.08 | 45 |
| deportes_previo | todas | 10709 | 98.04c | 97.23% | -0.81 pts | -1.12 a -0.51 | 312 |
| deportes_previo | tocadas | 10460 | 98.08c | 97.21% | -0.87 pts | -1.18 a -0.56 | 307 |
| otros_cierre | todas | 2271 | 98.93c | 97.93% | -1.00 pts | -1.58 a -0.42 | 47 |
| otros_cierre | tocadas | 2086 | 98.89c | 97.75% | -1.14 pts | -1.77 a -0.51 | 47 |
| post_fin_90_97 | todas | 449 | 94.05c | 93.10% | -0.95 pts | -3.28 a +1.37 | 31 |
| post_fin_90_97 | tocadas | 380 | 94.12c | 91.84% | -2.28 pts | -5.00 a +0.45 | 31 |
| TOTAL | todas | 22077 | 98.32c | 97.81% | -0.51 pts | -0.70 a -0.32 | 499 |
| TOTAL | tocadas | 20933 | 98.35c | 97.71% | -0.64 pts | -0.84 a -0.44 | 494 |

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

Aun no hay veredicto: van 355 operaciones cerradas en 17.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
