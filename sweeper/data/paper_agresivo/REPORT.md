# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 19.4 de 28 | corridas: 467
- Capital inicial: $1,000.00 | valor actual: $885.67 | P&L: $-114.33 (-11.43%)
- Efectivo libre: $0.26 | en ordenes abiertas: $316.30 (5) | en posiciones: $565.41 (9)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 931 colocadas, 413 llenadas, 409 tocadas sin llenarse (sorteo 30%), 104 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 103 | 98.84c | 100.00% | 96.4-100.0% | +1.16 pts | $+80.50 | 0.16 |
| deportes_previo | 223 | 97.94c | 96.52% | 94.3-98.8% | -1.43 pts | $-241.77 | 0.23 |
| otros_cierre | 66 | 99.57c | 100.00% | 94.5-100.0% | +0.43 pts | $+19.07 | 0.99 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 404 | 98.38c | 97.98% | 96.8-99.3% | -0.40 pts | $-118.03 | 0.35 |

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
| $84.68 | 98.9c | 98.7c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $84.68 | 96.4c | 98.6c | otros_cierre |  | Will Jensen Huang say "Apology" during his GTC Washington, D.C. keynote? |
| $9.78 | 99.7c | 99.4c | otros_cierre |  | Will MrBeast's next video get 100 million or more views on day 4? |
| $87.33 | 98.8c | 100.0c | cripto_cierre |  | Gold (XAUUSD) Up or Down on December 2? |
| $87.90 | 95.6c | 96.9c | deportes_previo |  | Spread: CA Nacional Potosí (-2.5) |
| $5.45 | 98.3c | 95.2c | deportes_previo |  | Spread: Once Caldas (-3.5) |
| $84.74 | 97.6c | 97.6c | deportes_previo |  | Western Michigan Broncos vs. Wisconsin Badgers (W) |
| $88.44 | 99.2c | 99.2c | cripto_cierre |  | Solana Up or Down - December 2, 4:00PM-8:00PM ET |
| $32.43 | 99.6c | 99.8c | otros_cierre |  | Will the next Claude Opus model (5.6+) be released on December 2, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 25795 | abiertas: 2135 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6729 | 98.80c | 98.96% | +0.16 pts | -0.08 a +0.41 | 70 |
| clima_cierre | tocadas | 6270 | 98.82c | 98.88% | +0.06 pts | -0.20 a +0.32 | 70 |
| cripto_cierre | todas | 3164 | 98.54c | 98.51% | -0.03 pts | -0.45 a +0.39 | 47 |
| cripto_cierre | tocadas | 2867 | 98.60c | 98.36% | -0.24 pts | -0.70 a +0.22 | 47 |
| deportes_previo | todas | 11888 | 98.06c | 97.22% | -0.83 pts | -1.12 a -0.54 | 351 |
| deportes_previo | tocadas | 11603 | 98.09c | 97.20% | -0.89 pts | -1.19 a -0.60 | 346 |
| otros_cierre | todas | 3517 | 99.03c | 98.64% | -0.39 pts | -0.77 a -0.01 | 48 |
| otros_cierre | tocadas | 3022 | 98.94c | 98.41% | -0.53 pts | -0.97 a -0.08 | 48 |
| post_fin_90_97 | todas | 497 | 93.99c | 93.76% | -0.23 pts | -2.34 a +1.88 | 31 |
| post_fin_90_97 | tocadas | 424 | 94.05c | 92.69% | -1.36 pts | -3.82 a +1.09 | 31 |
| TOTAL | todas | 25795 | 98.36c | 97.96% | -0.40 pts | -0.57 a -0.23 | 547 |
| TOTAL | tocadas | 24186 | 98.38c | 97.85% | -0.53 pts | -0.71 a -0.35 | 542 |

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

Aun no hay veredicto: van 404 operaciones cerradas en 19.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
