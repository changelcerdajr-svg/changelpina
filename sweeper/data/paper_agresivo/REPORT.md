# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 25.1 de 28 | corridas: 616
- Capital inicial: $1,000.00 | valor actual: $1,049.57 | P&L: $+49.57 (+4.96%)
- Efectivo libre: $4.20 | en ordenes abiertas: $322.89 (5) | en posiciones: $720.64 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1244 colocadas, 540 llenadas, 557 tocadas sin llenarse (sorteo 30%), 142 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 133 | 98.78c | 100.00% | 97.2-100.0% | +1.22 pts | $+111.66 | 0.15 |
| deportes_previo | 290 | 97.94c | 97.36% | 95.6-99.0% | -0.59 pts | $-131.41 | 0.22 |
| otros_cierre | 92 | 99.50c | 100.00% | 96.0-100.0% | +0.50 pts | $+29.80 | 0.89 |
| post_fin_90_97 | 9 | 95.09c | 100.00% | 70.1-100.0% | +4.91 pts | $+27.10 | 0.69 |
| TOTAL | 532 | 98.36c | 98.48% | 97.6-99.5% | +0.13 pts | $+47.73 | 0.34 |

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
| $94.40 | 99.7c | 99.8c | otros_cierre |  | Will "The Hunger Games: Sunrise on the Reaping" 3rd Weekend Box Office be betwee |
| $94.48 | 99.8c | 99.6c | otros_cierre |  | Will Landon Ellis be the 2026 Big Ten Receiving Yards Leader? |
| $15.01 | 99.8c | 98.0c | otros_cierre |  | Will Na'eem Abdul-Rahim Gladding be the 2026 Big Ten Receiving Yards Leader? |
| $101.72 | 98.9c | 97.2c | deportes_previo |  | Celtics vs. Hawks: O/U 182.5 |
| $103.50 | 98.9c | 96.8c | deportes_previo |  | Big Bash League, Women: 3rd Place vs 4th Place |
| $103.91 | 95.0c | 99.0c | deportes_previo |  | Amarante FC vs. AVS Futebol SAD: O/U 5.5 |
| $103.81 | 96.9c | 98.4c | deportes_previo |  | Spread: El Gouna SC (-1.5) |
| $103.83 | 99.5c | 99.9c | cripto_cierre |  | Will the price of Bitcoin be between $52,000 and $54,000 on December 8? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 34293 | abiertas: 2029 | abiertas mas de 7 dias despues de su fecha de fin: 16

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8890 | 98.83c | 98.90% | +0.07 pts | -0.14 a +0.29 | 98 |
| clima_cierre | tocadas | 8321 | 98.85c | 98.85% | -0.01 pts | -0.23 a +0.22 | 96 |
| cripto_cierre | todas | 4060 | 98.50c | 97.86% | -0.64 pts | -1.08 a -0.19 | 87 |
| cripto_cierre | tocadas | 3692 | 98.56c | 97.64% | -0.92 pts | -1.40 a -0.43 | 87 |
| deportes_previo | todas | 16372 | 98.07c | 97.27% | -0.80 pts | -1.05 a -0.56 | 474 |
| deportes_previo | tocadas | 15968 | 98.11c | 97.26% | -0.85 pts | -1.10 a -0.61 | 465 |
| otros_cierre | todas | 4365 | 98.98c | 98.79% | -0.20 pts | -0.52 a +0.13 | 53 |
| otros_cierre | tocadas | 3829 | 98.90c | 98.62% | -0.29 pts | -0.66 a +0.08 | 53 |
| post_fin_90_97 | todas | 606 | 93.96c | 94.22% | +0.26 pts | -1.58 a +2.11 | 35 |
| post_fin_90_97 | tocadas | 517 | 94.03c | 93.23% | -0.80 pts | -2.95 a +1.34 | 35 |
| TOTAL | todas | 34293 | 98.36c | 97.90% | -0.46 pts | -0.61 a -0.31 | 747 |
| TOTAL | tocadas | 32327 | 98.38c | 97.81% | -0.57 pts | -0.73 a -0.42 | 736 |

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

Aun no hay veredicto: van 532 operaciones cerradas en 25.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
