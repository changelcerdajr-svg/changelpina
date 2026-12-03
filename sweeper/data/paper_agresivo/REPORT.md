# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 19.6 de 28 | corridas: 470
- Capital inicial: $1,000.00 | valor actual: $886.61 | P&L: $-113.39 (-11.34%)
- Efectivo libre: $0.00 | en ordenes abiertas: $405.57 (7) | en posiciones: $478.18 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 937 colocadas, 414 llenadas, 412 tocadas sin llenarse (sorteo 30%), 104 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 105 | 98.84c | 100.00% | 96.5-100.0% | +1.16 pts | $+82.28 | 0.15 |
| deportes_previo | 223 | 97.94c | 96.52% | 94.3-98.8% | -1.43 pts | $-241.77 | 0.23 |
| otros_cierre | 66 | 99.57c | 100.00% | 94.5-100.0% | +0.43 pts | $+19.07 | 0.99 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 406 | 98.39c | 98.00% | 96.8-99.3% | -0.39 pts | $-116.25 | 0.35 |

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
| $84.68 | 98.9c | 99.2c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $84.68 | 96.4c | 98.5c | otros_cierre |  | Will Jensen Huang say "Apology" during his GTC Washington, D.C. keynote? |
| $9.78 | 99.7c | 99.4c | otros_cierre |  | Will MrBeast's next video get 100 million or more views on day 4? |
| $87.90 | 95.6c | 96.9c | deportes_previo |  | Spread: CA Nacional Potosí (-2.5) |
| $5.45 | 98.3c | 95.2c | deportes_previo |  | Spread: Once Caldas (-3.5) |
| $84.74 | 97.6c | 97.5c | deportes_previo |  | Western Michigan Broncos vs. Wisconsin Badgers (W) |
| $32.43 | 99.6c | 99.6c | otros_cierre |  | Will the next Claude Opus model (5.6+) be released on December 2, 2026? |
| $88.53 | 99.7c | 99.7c | otros_cierre |  | Next Grok Model (4.8+) released by December 2, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 25888 | abiertas: 2124 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6769 | 98.80c | 98.95% | +0.16 pts | -0.09 a +0.40 | 71 |
| clima_cierre | tocadas | 6306 | 98.82c | 98.87% | +0.05 pts | -0.21 a +0.31 | 71 |
| cripto_cierre | todas | 3174 | 98.54c | 98.52% | -0.02 pts | -0.44 a +0.39 | 47 |
| cripto_cierre | tocadas | 2874 | 98.60c | 98.36% | -0.24 pts | -0.70 a +0.22 | 47 |
| deportes_previo | todas | 11930 | 98.06c | 97.23% | -0.83 pts | -1.12 a -0.54 | 352 |
| deportes_previo | tocadas | 11644 | 98.09c | 97.20% | -0.89 pts | -1.19 a -0.60 | 347 |
| otros_cierre | todas | 3518 | 99.03c | 98.64% | -0.39 pts | -0.77 a -0.01 | 48 |
| otros_cierre | tocadas | 3023 | 98.94c | 98.41% | -0.53 pts | -0.97 a -0.08 | 48 |
| post_fin_90_97 | todas | 497 | 93.99c | 93.76% | -0.23 pts | -2.34 a +1.88 | 31 |
| post_fin_90_97 | tocadas | 424 | 94.05c | 92.69% | -1.36 pts | -3.82 a +1.09 | 31 |
| TOTAL | todas | 25888 | 98.36c | 97.96% | -0.40 pts | -0.57 a -0.23 | 549 |
| TOTAL | tocadas | 24271 | 98.38c | 97.85% | -0.53 pts | -0.71 a -0.35 | 544 |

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

Aun no hay veredicto: van 406 operaciones cerradas en 19.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
