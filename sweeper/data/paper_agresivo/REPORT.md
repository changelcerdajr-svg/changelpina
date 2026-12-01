# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 17.5 de 28 | corridas: 418
- Capital inicial: $1,000.00 | valor actual: $828.81 | P&L: $-171.19 (-17.12%)
- Efectivo libre: $0.00 | en ordenes abiertas: $377.76 (6) | en posiciones: $452.81 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 823 colocadas, 367 llenadas, 358 tocadas sin llenarse (sorteo 30%), 92 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 94 | 98.88c | 100.00% | 96.1-100.0% | +1.12 pts | $+71.36 | 0.16 |
| deportes_previo | 198 | 97.98c | 96.20% | 93.5-98.6% | -1.78 pts | $-276.10 | 0.24 |
| otros_cierre | 56 | 99.56c | 100.00% | 93.6-100.0% | +0.44 pts | $+16.54 | 0.36 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 359 | 98.41c | 97.78% | 96.4-99.2% | -0.63 pts | $-169.43 | 0.25 |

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
| $58.52 | 99.7c | 99.7c | otros_cierre |  | Will OpenAI’s valuation be between $900B and $1.00T at the end of November 2026? |
| $54.68 | 98.9c | 98.9c | deportes_previo |  | Southern Indiana Screaming Eagles vs. Michigan Wolverines (W) |
| $11.70 | 96.5c | 98.6c | deportes_previo |  | Southeast Missouri State Redhawks vs. Wichita State Shockers |
| $82.68 | 99.6c | 99.6c | cripto_cierre |  | Bitcoin Up or Down - November 30, 4:00PM-8:00PM ET |
| $30.82 | 98.1c | 98.1c | deportes_previo |  | 1Q Spread: Panthers (-10.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 22222 | abiertas: 3022 | abiertas mas de 7 dias despues de su fecha de fin: 11

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5954 | 98.80c | 98.93% | +0.13 pts | -0.13 a +0.39 | 64 |
| clima_cierre | tocadas | 5551 | 98.83c | 98.85% | +0.02 pts | -0.26 a +0.30 | 64 |
| cripto_cierre | todas | 2752 | 98.57c | 98.36% | -0.20 pts | -0.67 a +0.27 | 45 |
| cripto_cierre | tocadas | 2510 | 98.64c | 98.21% | -0.43 pts | -0.94 a +0.08 | 45 |
| deportes_previo | todas | 10761 | 98.04c | 97.24% | -0.80 pts | -1.11 a -0.50 | 312 |
| deportes_previo | tocadas | 10509 | 98.08c | 97.22% | -0.86 pts | -1.17 a -0.55 | 307 |
| otros_cierre | todas | 2302 | 98.92c | 97.96% | -0.96 pts | -1.54 a -0.39 | 47 |
| otros_cierre | tocadas | 2117 | 98.88c | 97.78% | -1.10 pts | -1.72 a -0.47 | 47 |
| post_fin_90_97 | todas | 453 | 94.03c | 93.16% | -0.88 pts | -3.18 a +1.43 | 31 |
| post_fin_90_97 | tocadas | 384 | 94.10c | 91.93% | -2.17 pts | -4.87 a +0.52 | 31 |
| TOTAL | todas | 22222 | 98.32c | 97.82% | -0.50 pts | -0.69 a -0.31 | 499 |
| TOTAL | tocadas | 21071 | 98.35c | 97.73% | -0.62 pts | -0.82 a -0.43 | 494 |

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

Aun no hay veredicto: van 359 operaciones cerradas en 17.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
