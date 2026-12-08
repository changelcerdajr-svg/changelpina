# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 25.3 de 28 | corridas: 620
- Capital inicial: $1,000.00 | valor actual: $1,048.32 | P&L: $+48.32 (+4.83%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $233.53 (4) | en posiciones: $823.51 (9)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1255 colocadas, 544 llenadas, 564 tocadas sin llenarse (sorteo 30%), 143 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 134 | 98.79c | 100.00% | 97.2-100.0% | +1.21 pts | $+112.19 | 0.15 |
| deportes_previo | 292 | 97.93c | 97.38% | 95.6-99.1% | -0.54 pts | $-122.62 | 0.22 |
| otros_cierre | 92 | 99.50c | 100.00% | 96.0-100.0% | +0.50 pts | $+29.80 | 0.89 |
| post_fin_90_97 | 9 | 95.09c | 100.00% | 70.1-100.0% | +4.91 pts | $+27.10 | 0.69 |
| TOTAL | 535 | 98.35c | 98.50% | 97.6-99.5% | +0.15 pts | $+57.04 | 0.34 |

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
| $101.72 | 98.9c | 98.0c | deportes_previo |  | Celtics vs. Hawks: O/U 182.5 |
| $103.50 | 98.9c | 96.8c | deportes_previo |  | Big Bash League, Women: 3rd Place vs 4th Place |
| $105.07 | 95.0c | 95.0c | deportes_previo |  | Spread: Shabab Al Ahli Dubai (-1.5) |
| $98.84 | 99.9c | 98.0c | otros_cierre |  | Will Apple (AAPL) close above $340 on December 8? |
| $105.25 | 98.9c | 96.7c | cripto_cierre |  | Microsoft (MSFT) Up or Down on December 8? |
| $105.25 | 97.0c | 96.1c | cripto_cierre |  | Amazon (AMZN) Up or Down on December 8? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 34538 | abiertas: 2051 | abiertas mas de 7 dias despues de su fecha de fin: 11

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8996 | 98.83c | 98.90% | +0.07 pts | -0.14 a +0.29 | 99 |
| clima_cierre | tocadas | 8422 | 98.85c | 98.85% | -0.00 pts | -0.23 a +0.22 | 97 |
| cripto_cierre | todas | 4139 | 98.50c | 97.90% | -0.60 pts | -1.04 a -0.16 | 87 |
| cripto_cierre | tocadas | 3771 | 98.56c | 97.69% | -0.87 pts | -1.35 a -0.39 | 87 |
| deportes_previo | todas | 16423 | 98.08c | 97.27% | -0.81 pts | -1.05 a -0.57 | 476 |
| deportes_previo | tocadas | 16017 | 98.11c | 97.25% | -0.86 pts | -1.11 a -0.61 | 467 |
| otros_cierre | todas | 4374 | 98.98c | 98.79% | -0.19 pts | -0.52 a +0.13 | 53 |
| otros_cierre | tocadas | 3836 | 98.90c | 98.62% | -0.28 pts | -0.65 a +0.08 | 53 |
| post_fin_90_97 | todas | 606 | 93.96c | 94.22% | +0.26 pts | -1.58 a +2.11 | 35 |
| post_fin_90_97 | tocadas | 517 | 94.03c | 93.23% | -0.80 pts | -2.95 a +1.34 | 35 |
| TOTAL | todas | 34538 | 98.36c | 97.91% | -0.46 pts | -0.61 a -0.31 | 750 |
| TOTAL | tocadas | 32563 | 98.38c | 97.81% | -0.57 pts | -0.73 a -0.41 | 739 |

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

Aun no hay veredicto: van 535 operaciones cerradas en 25.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
