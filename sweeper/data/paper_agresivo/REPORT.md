# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 24.0 de 28 | corridas: 588
- Capital inicial: $1,000.00 | valor actual: $932.00 | P&L: $-68.00 (-6.80%)
- Efectivo libre: $0.00 | en ordenes abiertas: $94.17 (4) | en posiciones: $906.96 (12)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1192 colocadas, 514 llenadas, 535 tocadas sin llenarse (sorteo 30%), 139 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 122 | 98.78c | 100.00% | 96.9-100.0% | +1.22 pts | $+100.08 | 0.15 |
| deportes_previo | 276 | 97.97c | 97.19% | 95.3-99.0% | -0.77 pts | $-162.24 | 0.23 |
| otros_cierre | 88 | 99.50c | 100.00% | 95.8-100.0% | +0.50 pts | $+29.63 | 0.87 |
| post_fin_90_97 | 8 | 94.88c | 100.00% | 67.6-100.0% | +5.12 pts | $+23.08 | 0.62 |
| TOTAL | 502 | 98.37c | 98.38% | 97.4-99.5% | +0.01 pts | $+1.13 | 0.34 |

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
| $96.49 | 96.0c | 95.5c | post_fin_90_97 |  | Will 8+ ships transit the Strait of Hormuz on any day week of November 30? |
| $99.57 | 97.3c | 37.8c | deportes_previo |  | Spread: RNK Veres Rivne (-2.5) |
| $99.49 | 98.9c | 95.1c | deportes_previo |  | Spread: Abha Saudi Club (-2.5) |
| $25.93 | 98.6c | 88.3c | deportes_previo |  | Abha Saudi Club vs. Al Kholood Saudi Club: O/U 6.5 |
| $93.47 | 98.9c | 98.9c | cripto_cierre |  | Ethereum Up or Down - December 7, 8:30AM-8:45AM ET |
| $93.47 | 96.8c | 96.5c | deportes_previo |  | Spread: Sepsi OSK (-2.5) |
| $9.19 | 99.8c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,100 on December 7? |
| $95.29 | 99.5c | 99.9c | cripto_cierre |  | Will the price of Ethereum be above $1,200 on December 7? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 32880 | abiertas: 2145 | abiertas mas de 7 dias despues de su fecha de fin: 4

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8434 | 98.82c | 98.90% | +0.07 pts | -0.15 a +0.30 | 93 |
| clima_cierre | tocadas | 7885 | 98.85c | 98.83% | -0.01 pts | -0.25 a +0.22 | 92 |
| cripto_cierre | todas | 3909 | 98.50c | 97.85% | -0.65 pts | -1.10 a -0.20 | 84 |
| cripto_cierre | tocadas | 3543 | 98.57c | 97.63% | -0.94 pts | -1.44 a -0.44 | 84 |
| deportes_previo | todas | 15856 | 98.07c | 97.34% | -0.73 pts | -0.98 a -0.49 | 444 |
| deportes_previo | tocadas | 15464 | 98.11c | 97.32% | -0.79 pts | -1.04 a -0.54 | 436 |
| otros_cierre | todas | 4095 | 99.00c | 98.75% | -0.25 pts | -0.59 a +0.09 | 51 |
| otros_cierre | tocadas | 3577 | 98.93c | 98.57% | -0.35 pts | -0.74 a +0.03 | 51 |
| post_fin_90_97 | todas | 586 | 93.96c | 94.54% | +0.58 pts | -1.25 a +2.40 | 32 |
| post_fin_90_97 | tocadas | 505 | 94.03c | 93.66% | -0.37 pts | -2.48 a +1.74 | 32 |
| TOTAL | todas | 32880 | 98.36c | 97.92% | -0.43 pts | -0.59 a -0.28 | 704 |
| TOTAL | tocadas | 30974 | 98.38c | 97.83% | -0.55 pts | -0.71 a -0.39 | 695 |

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

Aun no hay veredicto: van 502 operaciones cerradas en 24.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
