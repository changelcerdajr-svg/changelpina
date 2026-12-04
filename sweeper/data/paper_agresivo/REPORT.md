# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 20.7 de 28 | corridas: 498
- Capital inicial: $1,000.00 | valor actual: $905.92 | P&L: $-94.08 (-9.41%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $554.50 (8) | en posiciones: $349.94 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 990 colocadas, 434 llenadas, 434 tocadas sin llenarse (sorteo 30%), 114 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 111 | 98.86c | 100.00% | 96.7-100.0% | +1.14 pts | $+85.67 | 0.15 |
| deportes_previo | 236 | 97.96c | 96.70% | 94.6-98.8% | -1.26 pts | $-225.87 | 0.23 |
| otros_cierre | 71 | 99.56c | 100.00% | 94.9-100.0% | +0.44 pts | $+20.46 | 0.95 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 430 | 98.40c | 98.10% | 97.0-99.4% | -0.30 pts | $-95.56 | 0.35 |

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
| $84.68 | 96.4c | 99.4c | otros_cierre |  | Will Jensen Huang say "Apology" during his GTC Washington, D.C. keynote? |
| $90.42 | 95.0c | 94.0c | deportes_previo |  | Spread: Kings (-3.5) |
| $90.16 | 99.9c | 99.1c | otros_cierre |  | Will a 6.0+ magnitude earthquake occur in United States this month? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 27193 | abiertas: 2677 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7158 | 98.80c | 98.97% | +0.17 pts | -0.07 a +0.40 | 74 |
| clima_cierre | tocadas | 6680 | 98.82c | 98.89% | +0.07 pts | -0.18 a +0.32 | 74 |
| cripto_cierre | todas | 3333 | 98.54c | 98.35% | -0.19 pts | -0.62 a +0.24 | 55 |
| cripto_cierre | tocadas | 3018 | 98.60c | 98.18% | -0.42 pts | -0.90 a +0.05 | 55 |
| deportes_previo | todas | 12638 | 98.06c | 97.26% | -0.79 pts | -1.07 a -0.51 | 367 |
| deportes_previo | tocadas | 12337 | 98.09c | 97.24% | -0.86 pts | -1.14 a -0.57 | 362 |
| otros_cierre | todas | 3566 | 99.03c | 98.65% | -0.37 pts | -0.75 a +0.00 | 48 |
| otros_cierre | tocadas | 3071 | 98.94c | 98.44% | -0.50 pts | -0.94 a -0.07 | 48 |
| post_fin_90_97 | todas | 498 | 93.99c | 93.78% | -0.22 pts | -2.32 a +1.89 | 31 |
| post_fin_90_97 | tocadas | 425 | 94.06c | 92.71% | -1.35 pts | -3.80 a +1.10 | 31 |
| TOTAL | todas | 27193 | 98.36c | 97.96% | -0.40 pts | -0.57 a -0.24 | 575 |
| TOTAL | tocadas | 25531 | 98.38c | 97.85% | -0.53 pts | -0.70 a -0.35 | 570 |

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

Aun no hay veredicto: van 430 operaciones cerradas en 20.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
