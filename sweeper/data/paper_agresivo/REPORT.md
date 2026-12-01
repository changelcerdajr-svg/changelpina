# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 17.6 de 28 | corridas: 421
- Capital inicial: $1,000.00 | valor actual: $829.90 | P&L: $-170.10 (-17.01%)
- Efectivo libre: $0.00 | en ordenes abiertas: $464.60 (8) | en posiciones: $367.50 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 831 colocadas, 368 llenadas, 363 tocadas sin llenarse (sorteo 30%), 92 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 95 | 98.89c | 100.00% | 96.1-100.0% | +1.11 pts | $+71.69 | 0.16 |
| deportes_previo | 200 | 97.98c | 96.22% | 93.6-98.6% | -1.76 pts | $-274.89 | 0.23 |
| otros_cierre | 56 | 99.56c | 100.00% | 93.6-100.0% | +0.44 pts | $+16.54 | 0.36 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 362 | 98.41c | 97.79% | 96.4-99.2% | -0.62 pts | $-167.90 | 0.25 |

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
| $35.36 | 99.8c | 97.5c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $4.5m and $5.5m at auction? |
| $87.27 | 99.8c | 98.0c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $58.52 | 99.7c | 99.7c | otros_cierre |  | Will OpenAI’s valuation be between $900B and $1.00T at the end of November 2026? |
| $11.70 | 96.5c | 98.6c | deportes_previo |  | Southeast Missouri State Redhawks vs. Wichita State Shockers |
| $82.88 | 96.0c | 96.0c | deportes_previo |  | Pelicans vs. Kings: O/U 202.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 22894 | abiertas: 2516 | abiertas mas de 7 dias despues de su fecha de fin: 11

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5995 | 98.80c | 98.93% | +0.14 pts | -0.12 a +0.40 | 64 |
| clima_cierre | tocadas | 5590 | 98.83c | 98.86% | +0.03 pts | -0.25 a +0.31 | 64 |
| cripto_cierre | todas | 2759 | 98.57c | 98.37% | -0.20 pts | -0.67 a +0.27 | 45 |
| cripto_cierre | tocadas | 2517 | 98.63c | 98.21% | -0.42 pts | -0.93 a +0.09 | 45 |
| deportes_previo | todas | 10823 | 98.05c | 97.25% | -0.80 pts | -1.10 a -0.50 | 313 |
| deportes_previo | tocadas | 10567 | 98.08c | 97.23% | -0.86 pts | -1.16 a -0.55 | 308 |
| otros_cierre | todas | 2830 | 99.00c | 98.34% | -0.66 pts | -1.13 a -0.20 | 47 |
| otros_cierre | tocadas | 2427 | 98.91c | 98.06% | -0.84 pts | -1.39 a -0.30 | 47 |
| post_fin_90_97 | todas | 487 | 94.00c | 93.63% | -0.36 pts | -2.52 a +1.79 | 31 |
| post_fin_90_97 | tocadas | 415 | 94.07c | 92.53% | -1.54 pts | -4.05 a +0.97 | 31 |
| TOTAL | todas | 22894 | 98.34c | 97.88% | -0.46 pts | -0.64 a -0.27 | 500 |
| TOTAL | tocadas | 21516 | 98.36c | 97.77% | -0.59 pts | -0.78 a -0.39 | 495 |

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

Aun no hay veredicto: van 362 operaciones cerradas en 17.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
