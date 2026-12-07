# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 24.2 de 28 | corridas: 591
- Capital inicial: $1,000.00 | valor actual: $1,001.27 | P&L: $+1.27 (+0.13%)
- Efectivo libre: $1.58 | en ordenes abiertas: $189.38 (3) | en posiciones: $813.97 (11)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1197 colocadas, 515 llenadas, 538 tocadas sin llenarse (sorteo 30%), 141 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.31c | 100.00% | 67.6-100.0% | +1.69 pts | $+10.58 | 0.81 |
| cripto_cierre | 123 | 98.78c | 100.00% | 97.0-100.0% | +1.22 pts | $+101.12 | 0.15 |
| deportes_previo | 277 | 97.96c | 97.21% | 95.4-99.0% | -0.75 pts | $-159.48 | 0.23 |
| otros_cierre | 88 | 99.50c | 100.00% | 95.8-100.0% | +0.50 pts | $+29.63 | 0.87 |
| post_fin_90_97 | 8 | 94.88c | 100.00% | 67.6-100.0% | +5.12 pts | $+23.08 | 0.62 |
| TOTAL | 504 | 98.37c | 98.39% | 97.4-99.5% | +0.02 pts | $+4.93 | 0.34 |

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
| $99.49 | 98.9c | 98.9c | deportes_previo |  | Spread: Abha Saudi Club (-2.5) |
| $25.93 | 98.6c | 88.3c | deportes_previo |  | Abha Saudi Club vs. Al Kholood Saudi Club: O/U 6.5 |
| $93.47 | 96.8c | 96.5c | deportes_previo |  | Spread: Sepsi OSK (-2.5) |
| $9.19 | 99.8c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,100 on December 7? |
| $95.29 | 99.5c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,200 on December 7? |
| $100.06 | 99.3c | 100.0c | cripto_cierre |  | Will the price of Bitcoin be less than $50,000 on December 7? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 33060 | abiertas: 2233 | abiertas mas de 7 dias despues de su fecha de fin: 4

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 8553 | 98.82c | 98.90% | +0.08 pts | -0.14 a +0.30 | 94 |
| clima_cierre | tocadas | 8001 | 98.85c | 98.84% | -0.01 pts | -0.24 a +0.22 | 93 |
| cripto_cierre | todas | 3912 | 98.50c | 97.85% | -0.65 pts | -1.10 a -0.20 | 84 |
| cripto_cierre | tocadas | 3546 | 98.57c | 97.63% | -0.94 pts | -1.44 a -0.44 | 84 |
| deportes_previo | todas | 15900 | 98.07c | 97.33% | -0.74 pts | -0.98 a -0.49 | 446 |
| deportes_previo | tocadas | 15508 | 98.10c | 97.31% | -0.79 pts | -1.04 a -0.54 | 438 |
| otros_cierre | todas | 4107 | 99.00c | 98.76% | -0.25 pts | -0.58 a +0.09 | 51 |
| otros_cierre | tocadas | 3589 | 98.93c | 98.58% | -0.35 pts | -0.73 a +0.04 | 51 |
| post_fin_90_97 | todas | 588 | 93.96c | 94.56% | +0.59 pts | -1.23 a +2.41 | 32 |
| post_fin_90_97 | tocadas | 507 | 94.03c | 93.69% | -0.34 pts | -2.45 a +1.76 | 32 |
| TOTAL | todas | 33060 | 98.36c | 97.93% | -0.43 pts | -0.58 a -0.28 | 707 |
| TOTAL | tocadas | 31151 | 98.38c | 97.83% | -0.55 pts | -0.71 a -0.39 | 698 |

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

Aun no hay veredicto: van 504 operaciones cerradas en 24.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
