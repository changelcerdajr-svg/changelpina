# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 20.4 de 28 | corridas: 491
- Capital inicial: $1,000.00 | valor actual: $901.84 | P&L: $-98.16 (-9.82%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $326.61 (6) | en posiciones: $571.99 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 979 colocadas, 432 llenadas, 429 tocadas sin llenarse (sorteo 30%), 112 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 109 | 98.84c | 100.00% | 96.6-100.0% | +1.16 pts | $+84.70 | 0.15 |
| deportes_previo | 233 | 97.96c | 96.65% | 94.5-98.8% | -1.31 pts | $-230.74 | 0.23 |
| otros_cierre | 71 | 99.56c | 100.00% | 94.9-100.0% | +0.44 pts | $+20.46 | 0.95 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 425 | 98.40c | 98.07% | 97.0-99.4% | -0.33 pts | $-101.40 | 0.35 |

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
| $84.68 | 98.9c | 99.6c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $84.68 | 96.4c | 99.2c | otros_cierre |  | Will Jensen Huang say "Apology" during his GTC Washington, D.C. keynote? |
| $87.02 | 96.0c | 96.2c | deportes_previo |  | Spread: RKAV Volendam (-1.5) |
| $90.16 | 98.9c | 98.9c | deportes_previo |  | Maine Black Bears vs. Michigan State Spartans (W) |
| $61.53 | 99.6c | 99.6c | deportes_previo |  | St. Francis (IL) Fighting Saints vs. Fordham Rams |
| $90.16 | 99.9c | 99.9c | otros_cierre |  | Will a 6.0+ magnitude earthquake occur in United States this month? |
| $73.77 | 99.8c | 99.8c | cripto_cierre |  | Will Bitcoin reach $64,000 on December 3? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 26887 | abiertas: 2559 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7054 | 98.80c | 98.95% | +0.15 pts | -0.08 a +0.39 | 74 |
| clima_cierre | tocadas | 6583 | 98.82c | 98.88% | +0.05 pts | -0.20 a +0.31 | 74 |
| cripto_cierre | todas | 3310 | 98.54c | 98.49% | -0.05 pts | -0.46 a +0.36 | 50 |
| cripto_cierre | tocadas | 3002 | 98.60c | 98.33% | -0.27 pts | -0.72 a +0.18 | 50 |
| deportes_previo | todas | 12466 | 98.06c | 97.24% | -0.82 pts | -1.10 a -0.53 | 365 |
| deportes_previo | tocadas | 12169 | 98.09c | 97.21% | -0.88 pts | -1.17 a -0.59 | 360 |
| otros_cierre | todas | 3559 | 99.03c | 98.65% | -0.38 pts | -0.75 a -0.00 | 48 |
| otros_cierre | tocadas | 3064 | 98.94c | 98.43% | -0.51 pts | -0.95 a -0.07 | 48 |
| post_fin_90_97 | todas | 498 | 93.99c | 93.78% | -0.22 pts | -2.32 a +1.89 | 31 |
| post_fin_90_97 | tocadas | 425 | 94.06c | 92.71% | -1.35 pts | -3.80 a +1.10 | 31 |
| TOTAL | todas | 26887 | 98.36c | 97.97% | -0.40 pts | -0.56 a -0.23 | 568 |
| TOTAL | tocadas | 25243 | 98.38c | 97.85% | -0.53 pts | -0.70 a -0.35 | 563 |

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

Aun no hay veredicto: van 425 operaciones cerradas en 20.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
