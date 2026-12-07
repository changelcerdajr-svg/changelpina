# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 23.8 de 28 | corridas: 582
- Capital inicial: $1,000.00 | valor actual: $995.76 | P&L: $-4.24 (-0.42%)
- Efectivo libre: $0.00 | en ordenes abiertas: $399.96 (7) | en posiciones: $596.93 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1180 colocadas, 508 llenadas, 527 tocadas sin llenarse (sorteo 30%), 138 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 121 | 98.82c | 100.00% | 96.9-100.0% | +1.18 pts | $+95.94 | 0.15 |
| deportes_previo | 275 | 97.96c | 97.18% | 95.3-99.0% | -0.78 pts | $-162.34 | 0.23 |
| otros_cierre | 88 | 99.50c | 100.00% | 95.8-100.0% | +0.50 pts | $+29.63 | 0.87 |
| post_fin_90_97 | 8 | 94.88c | 100.00% | 67.6-100.0% | +5.12 pts | $+23.08 | 0.62 |
| TOTAL | 500 | 98.38c | 98.37% | 97.4-99.4% | -0.00 pts | $-3.12 | 0.34 |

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
| $98.82 | 99.9c | 100.0c | deportes_previo |  | Counter-Strike: LAG Gaming vs Without a Roof (BO3) - ESL Challenger League North |
| $99.57 | 97.3c | 97.3c | deportes_previo |  | Spread: RNK Veres Rivne (-2.5) |
| $9.19 | 99.8c | 99.8c | cripto_cierre |  | Will the price of Ethereum be above $1,100 on December 7? |
| $95.29 | 99.5c | 99.5c | cripto_cierre |  | Will the price of Ethereum be above $1,200 on December 7? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 32701 | abiertas: 2063 | abiertas mas de 7 dias despues de su fecha de fin: 4

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8403 | 98.82c | 98.91% | +0.08 pts | -0.14 a +0.30 | 92 |
| clima_cierre | tocadas | 7854 | 98.85c | 98.84% | -0.01 pts | -0.24 a +0.23 | 91 |
| cripto_cierre | todas | 3899 | 98.50c | 97.85% | -0.66 pts | -1.11 a -0.20 | 84 |
| cripto_cierre | tocadas | 3533 | 98.57c | 97.62% | -0.95 pts | -1.45 a -0.45 | 84 |
| deportes_previo | todas | 15718 | 98.07c | 97.34% | -0.72 pts | -0.97 a -0.48 | 439 |
| deportes_previo | tocadas | 15326 | 98.11c | 97.33% | -0.78 pts | -1.03 a -0.53 | 431 |
| otros_cierre | todas | 4095 | 99.00c | 98.75% | -0.25 pts | -0.59 a +0.09 | 51 |
| otros_cierre | tocadas | 3577 | 98.93c | 98.57% | -0.35 pts | -0.74 a +0.03 | 51 |
| post_fin_90_97 | todas | 586 | 93.96c | 94.54% | +0.58 pts | -1.25 a +2.40 | 32 |
| post_fin_90_97 | tocadas | 505 | 94.03c | 93.66% | -0.37 pts | -2.48 a +1.74 | 32 |
| TOTAL | todas | 32701 | 98.36c | 97.93% | -0.43 pts | -0.58 a -0.27 | 698 |
| TOTAL | tocadas | 30795 | 98.38c | 97.83% | -0.54 pts | -0.70 a -0.38 | 689 |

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

Aun no hay veredicto: van 500 operaciones cerradas en 23.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
