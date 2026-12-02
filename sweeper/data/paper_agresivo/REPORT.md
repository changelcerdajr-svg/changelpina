# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 19.2 de 28 | corridas: 462
- Capital inicial: $1,000.00 | valor actual: $879.56 | P&L: $-120.44 (-12.04%)
- Efectivo libre: $0.00 | en ordenes abiertas: $245.42 (3) | en posiciones: $630.25 (11)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 917 colocadas, 408 llenadas, 402 tocadas sin llenarse (sorteo 30%), 104 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 102 | 98.83c | 100.00% | 96.4-100.0% | +1.17 pts | $+80.41 | 0.15 |
| deportes_previo | 218 | 97.95c | 96.46% | 94.1-98.7% | -1.49 pts | $-247.80 | 0.23 |
| otros_cierre | 65 | 99.56c | 100.00% | 94.4-100.0% | +0.44 pts | $+18.89 | 0.97 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 397 | 98.38c | 97.96% | 96.7-99.3% | -0.43 pts | $-124.33 | 0.35 |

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
| $84.68 | 98.9c | 98.2c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $84.68 | 96.4c | 97.5c | otros_cierre |  | Will Jensen Huang say "Apology" during his GTC Washington, D.C. keynote? |
| $79.48 | 96.2c | 99.4c | deportes_previo |  | Spread: FC Baník Ostrava (-1.5) |
| $87.22 | 99.4c | 99.4c | deportes_previo |  | Spread: FC Baník Ostrava (-2.5) |
| $7.74 | 97.2c | 97.4c | deportes_previo |  | FC Slovan Liberec vs. FC Baník Ostrava: O/U 6.5 |
| $9.78 | 99.7c | 99.4c | otros_cierre |  | Will MrBeast's next video get 100 million or more views on day 4? |
| $38.97 | 95.0c | 99.8c | deportes_previo |  | Spread: Cádiz CF (-2.5) |
| $44.72 | 99.8c | 99.8c | deportes_previo |  | Spread: Maccabi Haifa FC (-3.5) |
| $47.14 | 99.8c | 97.7c | cripto_cierre |  | Google (GOOGL) Up or Down on December 2? |
| $87.33 | 98.8c | 98.8c | cripto_cierre |  | Gold (XAUUSD) Up or Down on December 2? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 25446 | abiertas: 2242 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6621 | 98.79c | 98.96% | +0.16 pts | -0.08 a +0.41 | 69 |
| clima_cierre | tocadas | 6171 | 98.82c | 98.88% | +0.06 pts | -0.20 a +0.32 | 69 |
| cripto_cierre | todas | 3152 | 98.55c | 98.51% | -0.04 pts | -0.46 a +0.38 | 47 |
| cripto_cierre | tocadas | 2857 | 98.61c | 98.35% | -0.25 pts | -0.72 a +0.21 | 47 |
| deportes_previo | todas | 11675 | 98.06c | 97.25% | -0.81 pts | -1.10 a -0.52 | 342 |
| deportes_previo | tocadas | 11404 | 98.09c | 97.23% | -0.86 pts | -1.16 a -0.57 | 337 |
| otros_cierre | todas | 3501 | 99.03c | 98.63% | -0.40 pts | -0.78 a -0.01 | 48 |
| otros_cierre | tocadas | 3008 | 98.94c | 98.40% | -0.54 pts | -0.98 a -0.09 | 48 |
| post_fin_90_97 | todas | 497 | 93.99c | 93.76% | -0.23 pts | -2.34 a +1.88 | 31 |
| post_fin_90_97 | tocadas | 424 | 94.05c | 92.69% | -1.36 pts | -3.82 a +1.09 | 31 |
| TOTAL | todas | 25446 | 98.36c | 97.97% | -0.39 pts | -0.56 a -0.22 | 537 |
| TOTAL | tocadas | 23864 | 98.38c | 97.86% | -0.52 pts | -0.70 a -0.34 | 532 |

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

Aun no hay veredicto: van 397 operaciones cerradas en 19.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
