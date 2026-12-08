# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 24.5 de 28 | corridas: 600
- Capital inicial: $1,000.00 | valor actual: $1,025.40 | P&L: $+25.40 (+2.54%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $7.77 (1) | en posiciones: $1,022.97 (13)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1223 colocadas, 532 llenadas, 549 tocadas sin llenarse (sorteo 30%), 141 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 130 | 98.76c | 100.00% | 97.1-100.0% | +1.24 pts | $+111.04 | 0.15 |
| deportes_previo | 284 | 97.95c | 97.29% | 95.5-99.0% | -0.66 pts | $-143.60 | 0.22 |
| otros_cierre | 89 | 99.50c | 100.00% | 95.9-100.0% | +0.50 pts | $+29.64 | 0.86 |
| post_fin_90_97 | 8 | 94.88c | 100.00% | 67.6-100.0% | +5.12 pts | $+23.08 | 0.62 |
| TOTAL | 519 | 98.36c | 98.44% | 97.5-99.5% | +0.08 pts | $+30.74 | 0.33 |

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
| $90.16 | 99.9c | 99.1c | otros_cierre |  | Will a 6.0+ magnitude earthquake occur in United States this month? |
| $94.40 | 99.7c | 99.8c | otros_cierre |  | Will "The Hunger Games: Sunrise on the Reaping" 3rd Weekend Box Office be betwee |
| $94.48 | 99.8c | 99.6c | otros_cierre |  | Will Landon Ellis be the 2026 Big Ten Receiving Yards Leader? |
| $15.01 | 99.8c | 98.0c | otros_cierre |  | Will Na'eem Abdul-Rahim Gladding be the 2026 Big Ten Receiving Yards Leader? |
| $96.49 | 96.0c | 95.0c | post_fin_90_97 |  | Will 8+ ships transit the Strait of Hormuz on any day week of November 30? |
| $102.34 | 98.1c | 91.0c | deportes_previo |  | Hornets vs. Raptors: O/U 238.5 |
| $102.83 | 95.1c | 99.0c | deportes_previo |  | Spread: Cowboys (-14.5) |
| $102.83 | 98.8c | 99.0c | deportes_previo |  | Spread: Cowboys (-16.5) |
| $13.00 | 99.8c | 99.7c | otros_cierre |  | Next Grok Model (4.8+) released by December 7, 2026? |
| $102.22 | 99.8c | 99.8c | cripto_cierre |  | Will Bitcoin reach $55,000 on December 7? |
| $101.72 | 98.9c | 98.9c | deportes_previo |  | Celtics vs. Hawks: O/U 182.5 |
| $102.43 | 99.6c | 99.6c | cripto_cierre |  | Will Bitcoin reach $53,000 on December 7? |
| $5.07 | 99.8c | 99.8c | cripto_cierre |  | Will Ethereum reach $1,700 on December 7? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 33427 | abiertas: 2203 | abiertas mas de 7 dias despues de su fecha de fin: 4

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8693 | 98.82c | 98.90% | +0.07 pts | -0.15 a +0.29 | 96 |
| clima_cierre | tocadas | 8134 | 98.85c | 98.83% | -0.02 pts | -0.25 a +0.21 | 95 |
| cripto_cierre | todas | 4001 | 98.50c | 97.90% | -0.60 pts | -1.04 a -0.16 | 84 |
| cripto_cierre | tocadas | 3634 | 98.57c | 97.69% | -0.88 pts | -1.36 a -0.39 | 84 |
| deportes_previo | todas | 16011 | 98.07c | 97.32% | -0.75 pts | -1.00 a -0.51 | 451 |
| deportes_previo | tocadas | 15615 | 98.11c | 97.31% | -0.80 pts | -1.05 a -0.55 | 442 |
| otros_cierre | todas | 4120 | 99.00c | 98.76% | -0.24 pts | -0.57 a +0.10 | 51 |
| otros_cierre | tocadas | 3602 | 98.92c | 98.58% | -0.34 pts | -0.72 a +0.04 | 51 |
| post_fin_90_97 | todas | 602 | 93.96c | 94.35% | +0.40 pts | -1.44 a +2.23 | 34 |
| post_fin_90_97 | tocadas | 513 | 94.03c | 93.37% | -0.66 pts | -2.79 a +1.48 | 34 |
| TOTAL | todas | 33427 | 98.36c | 97.92% | -0.44 pts | -0.59 a -0.29 | 716 |
| TOTAL | tocadas | 31498 | 98.38c | 97.83% | -0.55 pts | -0.71 a -0.39 | 706 |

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

Aun no hay veredicto: van 519 operaciones cerradas en 24.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
