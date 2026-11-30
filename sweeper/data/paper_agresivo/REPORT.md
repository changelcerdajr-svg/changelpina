# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 16.7 de 28 | corridas: 397
- Capital inicial: $1,000.00 | valor actual: $807.56 | P&L: $-192.44 (-19.24%)
- Efectivo libre: $0.00 | en ordenes abiertas: $284.81 (5) | en posiciones: $528.27 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 779 colocadas, 351 llenadas, 336 tocadas sin llenarse (sorteo 30%), 87 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 91 | 98.87c | 100.00% | 95.9-100.0% | +1.13 pts | $+69.22 | 0.16 |
| deportes_previo | 188 | 97.98c | 96.03% | 93.2-98.5% | -1.95 pts | $-289.90 | 0.24 |
| otros_cierre | 54 | 99.56c | 100.00% | 93.4-100.0% | +0.44 pts | $+15.93 | 0.31 |
| post_fin_90_97 | 5 | 96.02c | 100.00% | 56.6-100.0% | +3.98 pts | $+9.89 | 0.63 |
| TOTAL | 343 | 98.41c | 97.68% | 96.2-99.2% | -0.73 pts | $-186.92 | 0.25 |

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
| $86.14 | 99.8c | 100.0c | otros_cierre |  | Will Jess Wilson be the next Premier of Victoria? |
| $53.43 | 99.2c | 98.4c | otros_cierre |  | Will "Hershey" 5-Day Opening Weekend Box Office be between 5m and 6m? |
| $12.51 | 93.0c | 93.0c | post_fin_90_97 |  | Will the highest temperature in San Francisco be between 62-63°F on November 29? |
| $80.81 | 98.7c | 98.7c | deportes_previo |  | Spread: CF Pachuca (-2.5) |
| $80.98 | 97.9c | 94.0c | deportes_previo |  | Spread: Club León FC (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 21009 | abiertas: 3080 | abiertas mas de 7 dias despues de su fecha de fin: 9

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5641 | 98.80c | 98.94% | +0.14 pts | -0.13 a +0.41 | 60 |
| clima_cierre | tocadas | 5262 | 98.83c | 98.86% | +0.03 pts | -0.25 a +0.32 | 60 |
| cripto_cierre | todas | 2565 | 98.55c | 98.32% | -0.23 pts | -0.72 a +0.26 | 43 |
| cripto_cierre | tocadas | 2332 | 98.62c | 98.16% | -0.47 pts | -1.01 a +0.07 | 43 |
| deportes_previo | todas | 10269 | 98.03c | 97.28% | -0.75 pts | -1.07 a -0.44 | 284 |
| deportes_previo | tocadas | 10028 | 98.07c | 97.26% | -0.81 pts | -1.13 a -0.49 | 279 |
| otros_cierre | todas | 2115 | 98.92c | 97.87% | -1.05 pts | -1.66 a -0.44 | 45 |
| otros_cierre | tocadas | 1951 | 98.88c | 97.69% | -1.19 pts | -1.85 a -0.52 | 45 |
| post_fin_90_97 | todas | 419 | 94.09c | 92.60% | -1.49 pts | -3.97 a +1.00 | 31 |
| post_fin_90_97 | tocadas | 352 | 94.17c | 91.19% | -2.98 pts | -5.91 a -0.05 | 31 |
| TOTAL | todas | 21009 | 98.31c | 97.82% | -0.49 pts | -0.69 a -0.30 | 463 |
| TOTAL | tocadas | 19925 | 98.35c | 97.72% | -0.62 pts | -0.83 a -0.42 | 458 |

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

Aun no hay veredicto: van 343 operaciones cerradas en 16.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
