# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 16.4 de 28 | corridas: 388
- Capital inicial: $1,000.00 | valor actual: $806.32 | P&L: $-193.68 (-19.37%)
- Efectivo libre: $0.00 | en ordenes abiertas: $116.55 (3) | en posiciones: $686.60 (10)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 767 colocadas, 348 llenadas, 332 tocadas sin llenarse (sorteo 30%), 84 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 91 | 98.87c | 100.00% | 95.9-100.0% | +1.13 pts | $+69.22 | 0.16 |
| deportes_previo | 183 | 97.99c | 95.91% | 93.0-98.5% | -2.08 pts | $-299.83 | 0.24 |
| otros_cierre | 54 | 99.56c | 100.00% | 93.4-100.0% | +0.44 pts | $+15.93 | 0.31 |
| post_fin_90_97 | 5 | 96.02c | 100.00% | 56.6-100.0% | +3.98 pts | $+9.89 | 0.63 |
| TOTAL | 338 | 98.43c | 97.64% | 96.2-99.2% | -0.78 pts | $-196.85 | 0.25 |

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
| $53.43 | 99.2c | 98.4c | otros_cierre |  | Will "Hershey" 5-Day Opening Weekend Box Office be between 5m and 6m? |
| $12.51 | 93.0c | 93.0c | post_fin_90_97 |  | Will the highest temperature in San Francisco be between 62-63°F on November 29? |
| $80.02 | 96.9c | 98.9c | deportes_previo |  | Spread: KAA Gent (-1.5) |
| $80.02 | 98.0c | 99.2c | deportes_previo |  | Union Saint-Gilloise vs. KAA Gent: O/U 6.5 |
| $80.04 | 95.4c | 100.0c | deportes_previo |  | Jagiellonia Bialystok vs. RKS Radomiak Radom: O/U 0.5 |
| $80.04 | 97.9c | 97.9c | deportes_previo |  | Spread: Sporting CP (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 20487 | abiertas: 3301 | abiertas mas de 7 dias despues de su fecha de fin: 8

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5503 | 98.80c | 99.00% | +0.20 pts | -0.06 a +0.46 | 55 |
| clima_cierre | tocadas | 5132 | 98.83c | 98.93% | +0.10 pts | -0.18 a +0.38 | 55 |
| cripto_cierre | todas | 2547 | 98.57c | 98.31% | -0.26 pts | -0.75 a +0.24 | 43 |
| cripto_cierre | tocadas | 2319 | 98.63c | 98.15% | -0.49 pts | -1.03 a +0.06 | 43 |
| deportes_previo | todas | 9959 | 98.03c | 97.28% | -0.75 pts | -1.07 a -0.43 | 275 |
| deportes_previo | tocadas | 9719 | 98.07c | 97.27% | -0.80 pts | -1.13 a -0.48 | 270 |
| otros_cierre | todas | 2099 | 98.93c | 97.86% | -1.07 pts | -1.69 a -0.46 | 45 |
| otros_cierre | tocadas | 1936 | 98.88c | 97.68% | -1.21 pts | -1.87 a -0.54 | 45 |
| post_fin_90_97 | todas | 379 | 94.09c | 92.08% | -2.01 pts | -4.70 a +0.69 | 30 |
| post_fin_90_97 | tocadas | 317 | 94.17c | 90.54% | -3.63 pts | -6.82 a -0.44 | 30 |
| TOTAL | todas | 20487 | 98.32c | 97.84% | -0.49 pts | -0.69 a -0.29 | 448 |
| TOTAL | tocadas | 19423 | 98.36c | 97.74% | -0.61 pts | -0.82 a -0.41 | 443 |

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

Aun no hay veredicto: van 338 operaciones cerradas en 16.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
