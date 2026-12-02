# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 18.6 de 28 | corridas: 446
- Capital inicial: $1,000.00 | valor actual: $858.89 | P&L: $-141.11 (-14.11%)
- Efectivo libre: $0.00 | en ordenes abiertas: $345.17 (5) | en posiciones: $516.31 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 882 colocadas, 392 llenadas, 386 tocadas sin llenarse (sorteo 30%), 99 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 99 | 98.84c | 100.00% | 96.3-100.0% | +1.16 pts | $+78.28 | 0.16 |
| deportes_previo | 211 | 97.94c | 96.39% | 93.9-98.7% | -1.56 pts | $-254.16 | 0.23 |
| otros_cierre | 63 | 99.56c | 100.00% | 94.3-100.0% | +0.44 pts | $+18.58 | 0.99 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 384 | 98.39c | 97.91% | 96.6-99.3% | -0.49 pts | $-138.53 | 0.35 |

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
| $58.52 | 99.7c | 99.7c | otros_cierre |  | Will OpenAI’s valuation be between $900B and $1.00T at the end of November 2026? |
| $84.68 | 94.0c | 94.0c | post_fin_90_97 |  | Will the highest temperature in Dallas be between 68-69°F on December 1? |
| $84.68 | 98.9c | 96.0c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $84.68 | 96.4c | 96.5c | otros_cierre |  | Will Jensen Huang say "Apology" during his GTC Washington, D.C. keynote? |
| $84.78 | 99.0c | 99.0c | deportes_previo |  | Wagner Seahawks vs. Marquette Golden Eagles |
| $7.88 | 97.1c | 95.4c | deportes_previo |  | Hofstra Pride vs. Saint Mary's Gaels |
| $26.10 | 99.8c | 99.6c | otros_cierre |  | Will Adin Ross finish GTA VI by December 1? |
| $85.00 | 99.7c | 99.7c | otros_cierre |  | Will Alanzoka finish GTA VI by December 1? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 24661 | abiertas: 2061 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6388 | 98.80c | 98.94% | +0.14 pts | -0.11 a +0.39 | 68 |
| clima_cierre | tocadas | 5958 | 98.83c | 98.86% | +0.03 pts | -0.24 a +0.30 | 68 |
| cripto_cierre | todas | 3005 | 98.55c | 98.44% | -0.12 pts | -0.56 a +0.32 | 47 |
| cripto_cierre | tocadas | 2718 | 98.61c | 98.27% | -0.34 pts | -0.83 a +0.14 | 47 |
| deportes_previo | todas | 11336 | 98.05c | 97.23% | -0.81 pts | -1.11 a -0.52 | 332 |
| deportes_previo | tocadas | 11068 | 98.08c | 97.21% | -0.87 pts | -1.17 a -0.57 | 327 |
| otros_cierre | todas | 3441 | 99.03c | 98.61% | -0.42 pts | -0.81 a -0.03 | 48 |
| otros_cierre | tocadas | 2956 | 98.94c | 98.38% | -0.57 pts | -1.02 a -0.11 | 48 |
| post_fin_90_97 | todas | 491 | 94.00c | 93.69% | -0.31 pts | -2.45 a +1.82 | 31 |
| post_fin_90_97 | tocadas | 418 | 94.07c | 92.58% | -1.48 pts | -3.97 a +1.01 | 31 |
| TOTAL | todas | 24661 | 98.36c | 97.94% | -0.42 pts | -0.59 a -0.24 | 526 |
| TOTAL | tocadas | 23118 | 98.38c | 97.83% | -0.55 pts | -0.73 a -0.36 | 521 |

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

Aun no hay veredicto: van 384 operaciones cerradas en 18.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
