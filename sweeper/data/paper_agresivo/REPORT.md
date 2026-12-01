# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 17.6 de 28 | corridas: 420
- Capital inicial: $1,000.00 | valor actual: $830.42 | P&L: $-169.58 (-16.96%)
- Efectivo libre: $0.00 | en ordenes abiertas: $492.19 (8) | en posiciones: $339.30 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 829 colocadas, 367 llenadas, 362 tocadas sin llenarse (sorteo 30%), 92 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 95 | 98.89c | 100.00% | 96.1-100.0% | +1.11 pts | $+71.69 | 0.16 |
| deportes_previo | 199 | 97.98c | 96.21% | 93.6-98.6% | -1.77 pts | $-275.50 | 0.24 |
| otros_cierre | 56 | 99.56c | 100.00% | 93.6-100.0% | +0.44 pts | $+16.54 | 0.36 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 361 | 98.41c | 97.79% | 96.4-99.2% | -0.63 pts | $-168.51 | 0.25 |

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
| $35.36 | 99.8c | 99.8c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $4.5m and $5.5m at auction? |
| $87.27 | 99.8c | 98.4c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $58.52 | 99.7c | 99.7c | otros_cierre |  | Will OpenAI’s valuation be between $900B and $1.00T at the end of November 2026? |
| $54.68 | 98.9c | 98.9c | deportes_previo |  | Southern Indiana Screaming Eagles vs. Michigan Wolverines (W) |
| $11.70 | 96.5c | 98.6c | deportes_previo |  | Southeast Missouri State Redhawks vs. Wichita State Shockers |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 22304 | abiertas: 2997 | abiertas mas de 7 dias despues de su fecha de fin: 11

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5976 | 98.80c | 98.93% | +0.13 pts | -0.13 a +0.39 | 64 |
| clima_cierre | tocadas | 5571 | 98.83c | 98.85% | +0.02 pts | -0.25 a +0.30 | 64 |
| cripto_cierre | todas | 2756 | 98.57c | 98.37% | -0.20 pts | -0.67 a +0.27 | 45 |
| cripto_cierre | tocadas | 2514 | 98.64c | 98.21% | -0.43 pts | -0.94 a +0.09 | 45 |
| deportes_previo | todas | 10796 | 98.04c | 97.24% | -0.80 pts | -1.11 a -0.50 | 313 |
| deportes_previo | tocadas | 10542 | 98.08c | 97.22% | -0.86 pts | -1.17 a -0.55 | 308 |
| otros_cierre | todas | 2302 | 98.92c | 97.96% | -0.96 pts | -1.54 a -0.39 | 47 |
| otros_cierre | tocadas | 2117 | 98.88c | 97.78% | -1.10 pts | -1.72 a -0.47 | 47 |
| post_fin_90_97 | todas | 474 | 94.03c | 93.46% | -0.57 pts | -2.77 a +1.64 | 31 |
| post_fin_90_97 | tocadas | 405 | 94.09c | 92.35% | -1.75 pts | -4.31 a +0.82 | 31 |
| TOTAL | todas | 22304 | 98.32c | 97.83% | -0.49 pts | -0.68 a -0.30 | 500 |
| TOTAL | tocadas | 21149 | 98.35c | 97.73% | -0.62 pts | -0.81 a -0.42 | 495 |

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

Aun no hay veredicto: van 361 operaciones cerradas en 17.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
