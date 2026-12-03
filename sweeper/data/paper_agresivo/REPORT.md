# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 20.0 de 28 | corridas: 482
- Capital inicial: $1,000.00 | valor actual: $870.68 | P&L: $-129.32 (-12.93%)
- Efectivo libre: $0.00 | en ordenes abiertas: $441.93 (7) | en posiciones: $448.83 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 960 colocadas, 420 llenadas, 426 tocadas sin llenarse (sorteo 30%), 107 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 106 | 98.85c | 100.00% | 96.5-100.0% | +1.15 pts | $+82.31 | 0.15 |
| deportes_previo | 227 | 97.94c | 96.57% | 94.4-98.8% | -1.37 pts | $-235.19 | 0.23 |
| otros_cierre | 68 | 99.57c | 100.00% | 94.7-100.0% | +0.43 pts | $+19.46 | 0.97 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 413 | 98.39c | 98.02% | 96.9-99.3% | -0.36 pts | $-109.24 | 0.35 |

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
| $84.68 | 98.9c | 99.5c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $84.68 | 96.4c | 99.8c | otros_cierre |  | Will Jensen Huang say "Apology" during his GTC Washington, D.C. keynote? |
| $9.78 | 99.7c | 99.4c | otros_cierre |  | Will MrBeast's next video get 100 million or more views on day 4? |
| $89.20 | 99.7c | 99.9c | deportes_previo |  | Counter-Strike: LAG Gaming vs Detonate - Map 1 Winner |
| $86.83 | 98.5c | 98.5c | deportes_previo |  | Spread: AGMK FC (-3.5) |
| $51.58 | 98.8c | 53.6c | deportes_previo |  | Spread: FC Andijon (-3.5) |
| $42.10 | 96.8c | 96.8c | deportes_previo |  | Spread: Al Ettifaq Saudi Club (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 26444 | abiertas: 2225 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6889 | 98.79c | 98.95% | +0.16 pts | -0.08 a +0.40 | 72 |
| clima_cierre | tocadas | 6421 | 98.82c | 98.88% | +0.06 pts | -0.20 a +0.31 | 72 |
| cripto_cierre | todas | 3216 | 98.55c | 98.54% | -0.01 pts | -0.42 a +0.40 | 47 |
| cripto_cierre | tocadas | 2912 | 98.61c | 98.39% | -0.22 pts | -0.67 a +0.23 | 47 |
| deportes_previo | todas | 12316 | 98.06c | 97.27% | -0.79 pts | -1.07 a -0.50 | 357 |
| deportes_previo | tocadas | 12022 | 98.09c | 97.25% | -0.85 pts | -1.13 a -0.56 | 352 |
| otros_cierre | todas | 3526 | 99.03c | 98.64% | -0.39 pts | -0.77 a -0.01 | 48 |
| otros_cierre | tocadas | 3031 | 98.94c | 98.42% | -0.52 pts | -0.97 a -0.08 | 48 |
| post_fin_90_97 | todas | 497 | 93.99c | 93.76% | -0.23 pts | -2.34 a +1.88 | 31 |
| post_fin_90_97 | tocadas | 424 | 94.05c | 92.69% | -1.36 pts | -3.82 a +1.09 | 31 |
| TOTAL | todas | 26444 | 98.36c | 97.98% | -0.38 pts | -0.55 a -0.21 | 555 |
| TOTAL | tocadas | 24810 | 98.38c | 97.87% | -0.51 pts | -0.69 a -0.33 | 550 |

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

Aun no hay veredicto: van 413 operaciones cerradas en 20.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
