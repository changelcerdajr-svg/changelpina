# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 15.2 de 28 | corridas: 356
- Capital inicial: $1,000.00 | valor actual: $939.61 | P&L: $-60.39 (-6.04%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $410.25 (7) | en posiciones: $548.74 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 709 colocadas, 322 llenadas, 300 tocadas sin llenarse (sorteo 30%), 80 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 84 | 98.84c | 100.00% | 95.6-100.0% | +1.16 pts | $+66.77 | 0.17 |
| deportes_previo | 169 | 98.04c | 97.02% | 94.1-99.1% | -1.03 pts | $-137.99 | 0.24 |
| otros_cierre | 52 | 99.56c | 100.00% | 93.1-100.0% | +0.44 pts | $+15.78 | 0.31 |
| post_fin_90_97 | 4 | 95.70c | 100.00% | 51.0-100.0% | +4.30 pts | $+6.48 | 0.65 |
| TOTAL | 314 | 98.47c | 98.30% | 96.8-99.5% | -0.17 pts | $-41.01 | 0.25 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-99.67 | 97.3c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |
| $-98.93 | 97.3c | 0.0 | deportes_previo | Spread: Kuwait (-2.5) |
| $-95.89 | 97.4c | 0.0 | deportes_previo | FC Schalke 04 vs. VfB Stuttgart: Neither team to score first? |
| $-91.92 | 95.0c | 0.0 | deportes_previo | Sudan vs. Senegal: O/U 5.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $91.77 | 99.8c | 82.8c | otros_cierre | si | Pakistan military action against Afghanistan by November 15, 2026? |
| $35.36 | 99.8c | 98.1c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $4.5m and $5.5m at auction? |
| $87.27 | 99.8c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $93.04 | 99.8c | 98.5c | deportes_previo |  | Prairie View A&M Panthers vs. Iowa Hawkeyes |
| $95.66 | 97.6c | 96.9c | deportes_previo |  | Angers SCO vs. Racing Club de Lens: O/U 6.5 |
| $71.55 | 99.9c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,400 on November 28? |
| $55.24 | 99.7c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $54,000 and $56,000 on November 28? |
| $18.84 | 99.6c | 99.6c | cripto_cierre |  | Will the price of Bitcoin be between $56,000 and $58,000 on November 28? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 18519 | abiertas: 3567 | abiertas mas de 7 dias despues de su fecha de fin: 8

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5136 | 98.80c | 99.01% | +0.20 pts | -0.07 a +0.47 | 51 |
| clima_cierre | tocadas | 4786 | 98.83c | 98.93% | +0.11 pts | -0.18 a +0.39 | 51 |
| cripto_cierre | todas | 2319 | 98.57c | 98.15% | -0.42 pts | -0.97 a +0.12 | 43 |
| cripto_cierre | tocadas | 2105 | 98.64c | 97.96% | -0.68 pts | -1.28 a -0.08 | 43 |
| deportes_previo | todas | 8709 | 98.05c | 97.36% | -0.68 pts | -1.02 a -0.35 | 234 |
| deportes_previo | tocadas | 8488 | 98.09c | 97.32% | -0.77 pts | -1.11 a -0.43 | 232 |
| otros_cierre | todas | 2057 | 98.92c | 97.81% | -1.11 pts | -1.74 a -0.48 | 45 |
| otros_cierre | tocadas | 1898 | 98.88c | 97.63% | -1.25 pts | -1.93 a -0.57 | 45 |
| post_fin_90_97 | todas | 298 | 94.05c | 92.62% | -1.43 pts | -4.37 a +1.51 | 22 |
| post_fin_90_97 | tocadas | 253 | 94.15c | 91.30% | -2.84 pts | -6.27 a +0.59 | 22 |
| TOTAL | todas | 18519 | 98.36c | 97.89% | -0.46 pts | -0.67 a -0.26 | 395 |
| TOTAL | tocadas | 17530 | 98.38c | 97.78% | -0.60 pts | -0.82 a -0.39 | 393 |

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

Aun no hay veredicto: van 314 operaciones cerradas en 15.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
