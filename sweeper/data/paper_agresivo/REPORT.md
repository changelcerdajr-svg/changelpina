# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 25.1 de 28 | corridas: 614
- Capital inicial: $1,000.00 | valor actual: $1,035.03 | P&L: $+35.03 (+3.50%)
- Efectivo libre: $2.75 | en ordenes abiertas: $223.83 (3) | en posiciones: $817.13 (9)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1242 colocadas, 540 llenadas, 557 tocadas sin llenarse (sorteo 30%), 142 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 133 | 98.78c | 100.00% | 97.2-100.0% | +1.22 pts | $+111.66 | 0.15 |
| deportes_previo | 290 | 97.94c | 97.36% | 95.6-99.0% | -0.59 pts | $-131.41 | 0.22 |
| otros_cierre | 92 | 99.50c | 100.00% | 96.0-100.0% | +0.50 pts | $+29.80 | 0.89 |
| post_fin_90_97 | 8 | 94.88c | 100.00% | 67.6-100.0% | +5.12 pts | $+23.08 | 0.62 |
| TOTAL | 531 | 98.36c | 98.48% | 97.6-99.5% | +0.12 pts | $+43.71 | 0.34 |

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
| $96.49 | 96.0c | 95.0c | post_fin_90_97 |  | Will 8+ ships transit the Strait of Hormuz on any day week of November 30? |
| $101.72 | 98.9c | 97.2c | deportes_previo |  | Celtics vs. Hawks: O/U 182.5 |
| $103.50 | 98.9c | 96.8c | deportes_previo |  | Big Bash League, Women: 3rd Place vs 4th Place |
| $103.91 | 95.0c | 92.5c | deportes_previo |  | Amarante FC vs. AVS Futebol SAD: O/U 5.5 |
| $103.81 | 96.9c | 96.4c | deportes_previo |  | Spread: El Gouna SC (-1.5) |
| $103.83 | 99.5c | 99.5c | cripto_cierre |  | Will the price of Bitcoin be between $52,000 and $54,000 on December 8? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 34176 | abiertas: 2072 | abiertas mas de 7 dias despues de su fecha de fin: 34

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8857 | 98.83c | 98.90% | +0.08 pts | -0.14 a +0.29 | 97 |
| clima_cierre | tocadas | 8288 | 98.85c | 98.85% | +0.00 pts | -0.23 a +0.23 | 95 |
| cripto_cierre | todas | 4052 | 98.50c | 97.93% | -0.57 pts | -1.01 a -0.13 | 84 |
| cripto_cierre | tocadas | 3684 | 98.56c | 97.72% | -0.84 pts | -1.32 a -0.36 | 84 |
| deportes_previo | todas | 16355 | 98.07c | 97.27% | -0.80 pts | -1.05 a -0.56 | 473 |
| deportes_previo | tocadas | 15951 | 98.11c | 97.26% | -0.85 pts | -1.10 a -0.60 | 464 |
| otros_cierre | todas | 4309 | 98.98c | 98.77% | -0.21 pts | -0.54 a +0.11 | 53 |
| otros_cierre | tocadas | 3790 | 98.91c | 98.60% | -0.31 pts | -0.68 a +0.06 | 53 |
| post_fin_90_97 | todas | 603 | 93.96c | 94.36% | +0.41 pts | -1.42 a +2.23 | 34 |
| post_fin_90_97 | tocadas | 514 | 94.03c | 93.39% | -0.64 pts | -2.78 a +1.49 | 34 |
| TOTAL | todas | 34176 | 98.36c | 97.91% | -0.45 pts | -0.60 a -0.30 | 741 |
| TOTAL | tocadas | 32227 | 98.38c | 97.82% | -0.56 pts | -0.72 a -0.41 | 730 |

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

Aun no hay veredicto: van 531 operaciones cerradas en 25.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
