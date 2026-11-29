# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 15.4 de 28 | corridas: 364
- Capital inicial: $1,000.00 | valor actual: $857.05 | P&L: $-142.95 (-14.29%)
- Efectivo libre: $0.00 | en ordenes abiertas: $321.82 (4) | en posiciones: $544.51 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 724 colocadas, 328 llenadas, 310 tocadas sin llenarse (sorteo 30%), 82 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 87 | 98.87c | 100.00% | 95.8-100.0% | +1.13 pts | $+67.09 | 0.17 |
| deportes_previo | 172 | 98.04c | 96.35% | 93.4-98.8% | -1.69 pts | $-230.96 | 0.24 |
| otros_cierre | 52 | 99.56c | 100.00% | 93.1-100.0% | +0.44 pts | $+15.78 | 0.31 |
| post_fin_90_97 | 4 | 95.70c | 100.00% | 51.0-100.0% | +4.30 pts | $+6.48 | 0.65 |
| TOTAL | 320 | 98.47c | 97.91% | 96.4-99.3% | -0.56 pts | $-133.66 | 0.25 |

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
| $86.44 | 96.0c | 86.0c | deportes_previo |  | UMass vs. Bowling Green: O/U 65.5 |
| $19.55 | 98.9c | 98.7c | deportes_previo |  | Long Beach State Beach vs. Portland Pilots (W) |
| $86.14 | 99.8c | 98.2c | otros_cierre |  | Will Jess Wilson be the next Premier of Victoria? |
| $44.02 | 99.7c | 99.5c | otros_cierre |  | Will the next Claude Opus model (5.6+) be released on November 28, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 19098 | abiertas: 3426 | abiertas mas de 7 dias despues de su fecha de fin: 8

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5232 | 98.80c | 99.01% | +0.20 pts | -0.06 a +0.47 | 52 |
| clima_cierre | tocadas | 4878 | 98.83c | 98.93% | +0.11 pts | -0.18 a +0.39 | 52 |
| cripto_cierre | todas | 2411 | 98.56c | 98.22% | -0.34 pts | -0.87 a +0.18 | 43 |
| cripto_cierre | tocadas | 2190 | 98.62c | 98.04% | -0.59 pts | -1.16 a -0.01 | 43 |
| deportes_previo | todas | 9037 | 98.04c | 97.25% | -0.79 pts | -1.13 a -0.46 | 253 |
| deportes_previo | tocadas | 8811 | 98.08c | 97.23% | -0.86 pts | -1.20 a -0.52 | 249 |
| otros_cierre | todas | 2079 | 98.93c | 97.84% | -1.10 pts | -1.72 a -0.48 | 45 |
| otros_cierre | tocadas | 1920 | 98.89c | 97.66% | -1.23 pts | -1.90 a -0.56 | 45 |
| post_fin_90_97 | todas | 339 | 94.10c | 91.45% | -2.65 pts | -5.60 a +0.30 | 29 |
| post_fin_90_97 | tocadas | 288 | 94.18c | 89.93% | -4.25 pts | -7.69 a -0.81 | 29 |
| TOTAL | todas | 19098 | 98.34c | 97.81% | -0.53 pts | -0.73 a -0.32 | 422 |
| TOTAL | tocadas | 18087 | 98.37c | 97.71% | -0.66 pts | -0.87 a -0.44 | 418 |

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

Aun no hay veredicto: van 320 operaciones cerradas en 15.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
