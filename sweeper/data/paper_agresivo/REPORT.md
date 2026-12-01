# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 18.4 de 28 | corridas: 440
- Capital inicial: $1,000.00 | valor actual: $842.63 | P&L: $-157.37 (-15.74%)
- Efectivo libre: $4.37 | en ordenes abiertas: $83.08 (1) | en posiciones: $761.12 (10)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 872 colocadas, 389 llenadas, 383 tocadas sin llenarse (sorteo 30%), 99 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 98 | 98.87c | 100.00% | 96.2-100.0% | +1.13 pts | $+74.78 | 0.16 |
| deportes_previo | 207 | 97.96c | 96.31% | 93.8-98.7% | -1.65 pts | $-263.56 | 0.23 |
| otros_cierre | 63 | 99.56c | 100.00% | 94.3-100.0% | +0.44 pts | $+18.58 | 0.99 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 379 | 98.42c | 97.87% | 96.6-99.3% | -0.54 pts | $-151.43 | 0.36 |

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
| $84.56 | 97.8c | 97.9c | deportes_previo |  | Spread: SD Huesca (-2.5) |
| $84.56 | 95.0c | 95.0c | deportes_previo |  | Will SC Genemuiden win on 2026-12-01? |
| $84.68 | 96.9c | 91.5c | deportes_previo |  | Spread: Wales (-1.5) |
| $84.02 | 96.0c | 96.0c | cripto_cierre |  | BNB Up or Down - December 1, 4:00PM-4:05PM ET |
| $84.66 | 99.6c | 98.0c | deportes_previo |  | Vassar Brewers vs. Bryant Bulldogs |
| $84.68 | 98.9c | 98.2c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $84.68 | 96.4c | 97.2c | otros_cierre |  | Will Jensen Huang say "Apology" during his GTC Washington, D.C. keynote? |
| $26.10 | 99.8c | 99.6c | otros_cierre |  | Will Adin Ross finish GTA VI by December 1? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 24234 | abiertas: 2150 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6284 | 98.80c | 98.93% | +0.14 pts | -0.12 a +0.39 | 67 |
| clima_cierre | tocadas | 5860 | 98.83c | 98.86% | +0.03 pts | -0.24 a +0.30 | 67 |
| cripto_cierre | todas | 2975 | 98.56c | 98.42% | -0.14 pts | -0.59 a +0.30 | 47 |
| cripto_cierre | tocadas | 2692 | 98.62c | 98.25% | -0.37 pts | -0.85 a +0.12 | 47 |
| deportes_previo | todas | 11166 | 98.05c | 97.21% | -0.84 pts | -1.14 a -0.54 | 330 |
| deportes_previo | tocadas | 10900 | 98.09c | 97.19% | -0.90 pts | -1.21 a -0.60 | 325 |
| otros_cierre | todas | 3318 | 99.02c | 98.55% | -0.47 pts | -0.87 a -0.06 | 48 |
| otros_cierre | tocadas | 2861 | 98.93c | 98.32% | -0.61 pts | -1.08 a -0.14 | 48 |
| post_fin_90_97 | todas | 491 | 94.00c | 93.69% | -0.31 pts | -2.45 a +1.82 | 31 |
| post_fin_90_97 | tocadas | 418 | 94.07c | 92.58% | -1.48 pts | -3.97 a +1.01 | 31 |
| TOTAL | todas | 24234 | 98.36c | 97.92% | -0.44 pts | -0.62 a -0.26 | 523 |
| TOTAL | tocadas | 22731 | 98.38c | 97.80% | -0.57 pts | -0.76 a -0.39 | 518 |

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

Aun no hay veredicto: van 379 operaciones cerradas en 18.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
