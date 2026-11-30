# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 17.0 de 28 | corridas: 406
- Capital inicial: $1,000.00 | valor actual: $808.88 | P&L: $-191.12 (-19.11%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $364.36 (7) | en posiciones: $452.64 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 790 colocadas, 354 llenadas, 342 tocadas sin llenarse (sorteo 30%), 87 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 91 | 98.87c | 100.00% | 95.9-100.0% | +1.13 pts | $+69.22 | 0.16 |
| deportes_previo | 190 | 97.98c | 96.07% | 93.3-98.5% | -1.91 pts | $-287.10 | 0.24 |
| otros_cierre | 55 | 99.56c | 100.00% | 93.5-100.0% | +0.44 pts | $+16.11 | 0.34 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 347 | 98.41c | 97.71% | 96.3-99.2% | -0.71 pts | $-183.00 | 0.25 |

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
| $80.86 | 99.3c | 91.3c | deportes_previo |  | Will Persiku Kudus win on 2026-11-30? |
| $81.35 | 98.9c | 100.0c | deportes_previo |  | Persiku Kudus vs. PSMS Medan: O/U 0.5 |
| $22.58 | 96.0c | 96.0c | deportes_previo |  | Spread: Punjab FC (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 21460 | abiertas: 3010 | abiertas mas de 7 dias despues de su fecha de fin: 9

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5737 | 98.80c | 98.94% | +0.14 pts | -0.12 a +0.40 | 61 |
| clima_cierre | tocadas | 5353 | 98.83c | 98.86% | +0.03 pts | -0.25 a +0.31 | 61 |
| cripto_cierre | todas | 2658 | 98.56c | 98.31% | -0.26 pts | -0.74 a +0.23 | 45 |
| cripto_cierre | tocadas | 2419 | 98.63c | 98.14% | -0.49 pts | -1.03 a +0.04 | 45 |
| deportes_previo | todas | 10509 | 98.03c | 97.19% | -0.84 pts | -1.15 a -0.53 | 310 |
| deportes_previo | tocadas | 10266 | 98.07c | 97.18% | -0.90 pts | -1.21 a -0.58 | 305 |
| otros_cierre | todas | 2132 | 98.92c | 97.89% | -1.03 pts | -1.64 a -0.43 | 45 |
| otros_cierre | tocadas | 1964 | 98.88c | 97.71% | -1.17 pts | -1.83 a -0.51 | 45 |
| post_fin_90_97 | todas | 424 | 94.10c | 92.69% | -1.41 pts | -3.87 a +1.04 | 31 |
| post_fin_90_97 | tocadas | 356 | 94.18c | 91.29% | -2.89 pts | -5.79 a +0.01 | 31 |
| TOTAL | todas | 21460 | 98.31c | 97.78% | -0.54 pts | -0.73 a -0.34 | 492 |
| TOTAL | tocadas | 20358 | 98.35c | 97.68% | -0.67 pts | -0.87 a -0.46 | 487 |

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

Aun no hay veredicto: van 347 operaciones cerradas en 17.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
